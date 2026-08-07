"""
HALF 3.0: Hierarchy Module
Implements hierarchical clustering (clusters of clusters).
"""

from cluster import Cluster
from constants import MIN_META_CLUSTER_SIZE, META_CLUSTER_STABILITY_THRESHOLD

class MetaCluster:
    """
    A cluster of clusters, representing a higher level of organization.
    Implements your vision of "molecules of molecules".
    """

    def __init__(self, meta_id):
        self.meta_id = meta_id
        self.clusters = {}  # {cluster_id: Cluster}
        self.shared_info = set()  # Info shared across all clusters
        self.meta_stability = 0.0
        self.level = 1  # Level in the hierarchy (1 = clusters, 2 = meta-clusters, etc.)

    def add_cluster(self, cluster):
        """
        Add a cluster to this meta-cluster.
        Can accept either Cluster or MetaCluster objects.
        """
        # Handle both Cluster and MetaCluster objects
        cluster_id = getattr(cluster, 'cluster_id', getattr(cluster, 'meta_id', None))
        if cluster_id is None:
            return
        if cluster_id not in self.clusters:
            self.clusters[cluster_id] = cluster
            # Handle both Cluster (shared_info) and MetaCluster (shared_info)
            shared = getattr(cluster, 'shared_info', set())
            self.shared_info.update(shared)
            self._update_meta_stability()

    def remove_cluster(self, cluster_id):
        """
        Remove a cluster from this meta-cluster.
        """
        if cluster_id in self.clusters:
            removed_cluster = self.clusters.pop(cluster_id)
            # Recalculate shared info
            self.shared_info = set()
            for cluster in self.clusters.values():
                shared = getattr(cluster, 'shared_info', set())
                self.shared_info.update(shared)
            self._update_meta_stability()
            return removed_cluster
        return None

    def _update_meta_stability(self):
        """
        Update the stability of the meta-cluster based on its clusters.
        """
        if not self.clusters:
            self.meta_stability = 0.0
            return

        # Stability is based on:
        # 1. Average stability of member clusters
        # 2. Size of the meta-cluster
        # Handle both Cluster (stability) and MetaCluster (meta_stability)
        avg_stability = sum(
            getattr(c, 'stability', getattr(c, 'meta_stability', 0.0)) 
            for c in self.clusters.values()
        ) / len(self.clusters)
        size_factor = min(1.0, len(self.clusters) / MIN_META_CLUSTER_SIZE)
        info_density = len(self.shared_info) / len(self.clusters) if self.clusters else 0

        self.meta_stability = (avg_stability * 0.5) + (size_factor * 0.3) + (info_density * 0.2)

    def is_stable(self):
        """
        Check if the meta-cluster is stable.
        """
        return self.meta_stability >= META_CLUSTER_STABILITY_THRESHOLD

    def get_center(self):
        """
        Get the approximate center of the meta-cluster.
        """
        if not self.clusters:
            return (0, 0)

        total_x = 0
        total_y = 0
        count = 0

        for cluster in self.clusters.values():
            # Handle both Cluster and MetaCluster
            if hasattr(cluster, 'cells'):
                # It's a Cluster
                for cell in cluster.cells:
                    if cell.x is not None and cell.y is not None:
                        total_x += cell.x
                        total_y += cell.y
                        count += 1
            elif hasattr(cluster, 'get_center'):
                # It's a MetaCluster, use its center
                cx, cy = cluster.get_center()
                total_x += cx
                total_y += cy
                count += 1

        if count > 0:
            return (total_x / count, total_y / count)
        return (0, 0)

    def get_info_density(self):
        """
        Get the information density of the meta-cluster.
        """
        if not self.clusters:
            return 0.0
        return len(self.shared_info) / len(self.clusters)

    def merge_with(self, other_meta_cluster):
        """
        Merge with another meta-cluster.
        """
        new_meta = MetaCluster(self.meta_id)
        new_meta.level = max(self.level, other_meta_cluster.level) + 1

        # Add all clusters from both
        for cluster in self.clusters.values():
            new_meta.add_cluster(cluster)
        for cluster in other_meta_cluster.clusters.values():
            new_meta.add_cluster(cluster)

        return new_meta

    def __len__(self):
        return len(self.clusters)

    def __repr__(self):
        return (f"MetaCluster(id={self.meta_id}, level={self.level}, "
                f"clusters={len(self.clusters)}, stability={self.meta_stability:.2f}, "
                f"info={len(self.shared_info)})")

class HierarchyManager:
    """
    Manages the hierarchical organization of clusters in the Colorverse.
    """

    def __init__(self):
        self.meta_clusters = {}  # {meta_id: MetaCluster}
        self.next_meta_id = 1
        self.max_levels = 3  # Maximum hierarchy depth

    def build_hierarchy(self, clusters):
        """
        Build a hierarchy from a set of clusters.
        Args:
            clusters: Dictionary of {cluster_id: Cluster}
        Returns:
            Dictionary of {meta_id: MetaCluster} at each level
        """
        self.meta_clusters = {}
        self.next_meta_id = 1

        # Level 1: Group clusters by proximity and shared info
        level_1 = self._group_clusters(clusters)

        # Build higher levels recursively
        current_level = level_1
        for level in range(2, self.max_levels + 1):
            current_level = self._group_meta_clusters(current_level)
            if not current_level:
                break

        return self.meta_clusters

    def _group_clusters(self, clusters):
        """
        Group clusters into meta-clusters based on proximity and shared info.
        """
        meta_clusters = {}
        visited = set()

        for cluster_id, cluster in clusters.items():
            if cluster_id in visited:
                continue

            # Start a new meta-cluster
            meta = MetaCluster(self.next_meta_id)
            self.next_meta_id += 1
            meta.add_cluster(cluster)
            visited.add(cluster_id)

            # Find similar clusters
            for other_id, other_cluster in clusters.items():
                if other_id in visited:
                    continue

                # Check if clusters are similar (shared info or proximity)
                if self._clusters_are_similar(cluster, other_cluster):
                    meta.add_cluster(other_cluster)
                    visited.add(other_id)

            meta_clusters[meta.meta_id] = meta

        self.meta_clusters.update(meta_clusters)
        return meta_clusters

    def _group_meta_clusters(self, meta_clusters):
        """
        Group meta-clusters into higher-level meta-clusters.
        """
        new_meta_clusters = {}
        visited = set()

        for meta_id, meta in meta_clusters.items():
            if meta_id in visited:
                continue

            # Start a new meta-meta-cluster
            new_meta = MetaCluster(self.next_meta_id)
            self.next_meta_id += 1
            new_meta.add_cluster(meta)
            visited.add(meta_id)

            # Find similar meta-clusters
            for other_id, other_meta in meta_clusters.items():
                if other_id in visited:
                    continue

                if self._meta_clusters_are_similar(meta, other_meta):
                    new_meta.add_cluster(other_meta)
                    visited.add(other_id)

            new_meta_clusters[new_meta.meta_id] = new_meta

        self.meta_clusters.update(new_meta_clusters)
        return new_meta_clusters

    def _clusters_are_similar(self, cluster1, cluster2, threshold=0.5):
        """
        Check if two clusters are similar enough to be grouped.
        """
        # Check shared info
        common_info = len(set(cluster1.shared_info) & set(cluster2.shared_info))
        total_info = len(set(cluster1.shared_info) | set(cluster2.shared_info))
        info_similarity = common_info / total_info if total_info > 0 else 0

        # Check spatial proximity (simple: distance between centers)
        center1 = cluster1.center_x, cluster1.center_y
        center2 = cluster2.center_x, cluster2.center_y
        distance = ((center1[0] - center2[0])**2 + (center1[1] - center2[1])**2)**0.5
        max_distance = (cluster1.size**2 + cluster2.size**2)**0.5
        spatial_similarity = 1 - (distance / max_distance) if max_distance > 0 else 1

        # Combined similarity
        combined = (info_similarity * 0.7) + (spatial_similarity * 0.3)
        return combined > threshold

    def _clusters_are_similar(self, cluster1, cluster2, threshold=0.5):
        """
        Check if two clusters are similar enough to be grouped.
        Similarity is based on:
        - Shared information
        - Spatial proximity
        """
        # 1. Information similarity
        common_info = len(set(cluster1.shared_info) & set(cluster2.shared_info))
        total_info = len(set(cluster1.shared_info) | set(cluster2.shared_info))
        info_similarity = common_info / total_info if total_info > 0 else 0.0

        # 2. Spatial similarity (distance between centers)
        dx = cluster1.center_x - cluster2.center_x
        dy = cluster1.center_y - cluster2.center_y
        distance = (dx**2 + dy**2)**0.5

        # 👇 KORREKTUR: Nutze len(cluster) statt cluster.size
        max_distance = (len(cluster1)**2 + len(cluster2)**2)**0.5  # 🔥 Fix: len() statt .size
        spatial_similarity = 1 - min(1.0, distance / max_distance) if max_distance > 0 else 1.0

        # Combined similarity (70% info, 30% spatial)
        combined = (info_similarity * 0.7) + (spatial_similarity * 0.3)
        return combined > threshold
        
    def _meta_clusters_are_similar(self, meta1, meta2, threshold=0.5):
        """
        Check if two meta-clusters are similar enough to be grouped.
        """
    # 1. Information similarity
        common_info = len(set(meta1.shared_info) & set(meta2.shared_info))
        total_info = len(set(meta1.shared_info) | set(meta2.shared_info))
        info_similarity = common_info / total_info if total_info > 0 else 0.0

    # 2. Stability similarity
        stability_diff = abs(meta1.meta_stability - meta2.meta_stability)
        stability_similarity = 1 - stability_diff

    # 3. Size similarity
    # 👇 KORREKTUR: Nutze len(meta) statt meta.size
        size1 = len(meta1)  # 🔥 Fix: len() statt .size
        size2 = len(meta2)  # 🔥 Fix: len() statt .size
        size_diff = abs(size1 - size2) / max(size1, size2, 1)
        size_similarity = 1 - size_diff

    # Combined similarity (60% info, 20% stability, 20% size)
        combined = (info_similarity * 0.6) + (stability_similarity * 0.2) + (size_similarity * 0.2)
        return combined > threshold

    def get_hierarchy_levels(self):
        """
        Get all hierarchy levels.
        Returns:
            Dictionary of {level: [meta_cluster_ids]}
        """
        levels = {}
        for meta_id, meta in self.meta_clusters.items():
            if meta.level not in levels:
                levels[meta.level] = []
            levels[meta.level].append(meta_id)
        return levels
