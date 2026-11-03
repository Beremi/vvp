#ifndef PRUCHOD_GRAFEM_H
#define PRUCHOD_GRAFEM_H

#include <stddef.h>
#include <stdint.h>

/*
 * Vrcholy neorientovaného grafu dosažitelné z vrcholu 0 nejvýše `n_steps` kroky.
 *
 * edges               pole délky 2*m ve tvaru [u_0, ..., u_{m-1}, v_0, ..., v_{m-1}];
 *                     hrana i spojuje vrcholy u_i a v_i; vrcholy jsou nezáporné (int32_t)
 * m                   počet hran
 * n_steps             maximální počet kroků
 * reachable_vertices  výstupní pole (zapisuje se), kapacita `reachable_capacity` prvků;
 *                     funkce do něj zapíše vzestupně seřazené dosažitelné vrcholy
 *                     a zbytek vyplní hodnotou -1
 * reachable_capacity  počet prvků výstupního pole
 *
 * Návratová hodnota:
 *   počet dosažitelných vrcholů (vždy >= 1, protože vrchol 0 je dosažitelný);
 *   může být VĚTŠÍ než `reachable_capacity` – pak je výstup zkrácený;
 *   0 znamená chybu (NULL ukazatel, nulová kapacita, záporný vrchol, nedostatek paměti).
 *
 * Funkce nealokuje nic, co by musel uvolnit volající; vstupní pole nemění.
 */
size_t reachable_in_n_steps(
    const int32_t *edges,
    size_t m,
    size_t n_steps,
    int32_t *reachable_vertices,
    size_t reachable_capacity
);

#endif
