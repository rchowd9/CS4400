def voronoi_grid(grid):
    sites = [(i, j) for i in range(len(grid)) for j in range(len(grid))
             if grid[i][j]]
    return voronoi_recursive(sites, grid)

def voronoi_recursive(sites, grid):
    if len(sites) <= 1:
        return build_cell(sites, grid)
    mid = len(sites) // 2
    left_sites = sites[:mid]
    right_sites = sites[mid:]
    left_voronoi = voronoi_recursive(left_sites, grid)
    right_voronoi = voronoi_recursive(right_sites, grid)
    return merge_voronoi(left_voronoi, right_voronoi, grid)
