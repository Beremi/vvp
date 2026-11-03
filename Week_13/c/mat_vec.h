#ifndef MAT_VEC_H
#define MAT_VEC_H

#include <stddef.h>

/* y = A @ x pro matici A (rows x cols) uloženou po řádcích (C-order):
   prvek A[i, j] je na indexu i * cols + j. Pole y má délku rows. */
void mat_vec(const double *A, const double *x, double *y, size_t rows, size_t cols);

#endif
