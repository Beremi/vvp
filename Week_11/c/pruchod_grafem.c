#include "pruchod_grafem.h"

#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

static void fill_with_sentinel(int32_t *buffer, size_t capacity) {
    for (size_t i = 0; i < capacity; ++i) {
        buffer[i] = -1;
    }
}

/* Největší index vrcholu, nebo -1, pokud je některý vrchol záporný. */
static int32_t find_max_vertex(const int32_t *edges, size_t n_entries) {
    int32_t max_vertex = 0;
    for (size_t i = 0; i < n_entries; ++i) {
        if (edges[i] < 0) {
            return -1;
        }
        if (edges[i] > max_vertex) {
            max_vertex = edges[i];
        }
    }
    return max_vertex;
}

/* CSR: neighbor_index[v] .. neighbor_index[v + 1] jsou pozice sousedů vrcholu v v poli neighbors. */
static int build_csr(
    const int32_t *edges,
    size_t m,
    size_t n_vertices,
    size_t *neighbor_index,
    int32_t *neighbors) {
    for (size_t i = 0; i < 2 * m; ++i) {
        neighbor_index[(size_t)edges[i] + 1] += 1;
    }
    for (size_t v = 1; v <= n_vertices; ++v) {
        neighbor_index[v] += neighbor_index[v - 1];
    }

    size_t *fill = (size_t *)malloc((n_vertices + 1) * sizeof(size_t));
    if (fill == NULL) {
        return 0;
    }
    memcpy(fill, neighbor_index, (n_vertices + 1) * sizeof(size_t));
    for (size_t i = 0; i < m; ++i) {
        int32_t u = edges[i];
        int32_t v = edges[i + m];
        neighbors[fill[(size_t)u]++] = v;
        neighbors[fill[(size_t)v]++] = u;
    }
    free(fill);
    return 1;
}

/* Zapíše indexy pravdivých prvků masky (nejvýše capacity), zbytek -1; vrací jejich celkový počet. */
static size_t mask_to_indices(const bool *mask, size_t n_vertices, int32_t *indices, size_t capacity) {
    size_t count = 0;
    for (size_t i = 0; i < n_vertices; ++i) {
        if (mask[i]) {
            if (count < capacity) {
                indices[count] = (int32_t)i;
            }
            count += 1;
        }
    }
    return count;
}

size_t reachable_in_n_steps(
    const int32_t *edges,
    size_t m,
    size_t n_steps,
    int32_t *reachable_vertices,
    size_t reachable_capacity) {
    if (reachable_vertices == NULL || reachable_capacity == 0) {
        return 0;
    }
    fill_with_sentinel(reachable_vertices, reachable_capacity);
    if ((m > 0 && edges == NULL) || m > SIZE_MAX / 2) {
        return 0;
    }

    int32_t max_vertex = find_max_vertex(edges, 2 * m);
    if (max_vertex < 0) {
        return 0;
    }
    size_t n_vertices = (size_t)max_vertex + 1;
    size_t result = 0;

    size_t *neighbor_index = (size_t *)calloc(n_vertices + 1, sizeof(size_t));
    int32_t *neighbors = (int32_t *)calloc(m > 0 ? 2 * m : 1, sizeof(int32_t));
    bool *reachable = (bool *)calloc(n_vertices, sizeof(bool));
    bool *frontier = (bool *)calloc(n_vertices, sizeof(bool));
    bool *next = (bool *)calloc(n_vertices, sizeof(bool));
    if (neighbor_index == NULL || neighbors == NULL || reachable == NULL || frontier == NULL ||
        next == NULL) {
        goto cleanup;
    }
    if (!build_csr(edges, m, n_vertices, neighbor_index, neighbors)) {
        goto cleanup;
    }

    reachable[0] = true;
    frontier[0] = true;
    for (size_t step = 0; step < n_steps; ++step) {
        memset(next, 0, n_vertices * sizeof(bool));
        for (size_t v = 0; v < n_vertices; ++v) {
            if (!frontier[v]) {
                continue;
            }
            for (size_t k = neighbor_index[v]; k < neighbor_index[v + 1]; ++k) {
                next[(size_t)neighbors[k]] = true;
            }
        }
        bool any_new = false;
        for (size_t v = 0; v < n_vertices; ++v) {
            frontier[v] = next[v] && !reachable[v];
            if (frontier[v]) {
                reachable[v] = true;
                any_new = true;
            }
        }
        if (!any_new) {
            break;
        }
    }
    result = mask_to_indices(reachable, n_vertices, reachable_vertices, reachable_capacity);

cleanup:
    free(neighbor_index);
    free(neighbors);
    free(reachable);
    free(frontier);
    free(next);
    return result;
}
