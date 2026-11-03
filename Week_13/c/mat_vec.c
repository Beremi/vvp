#include "mat_vec.h"

void mat_vec(const double *A, const double *x, double *y, size_t rows, size_t cols) {
    for (size_t i = 0; i < rows; ++i) {
        double acc = 0.0;
        for (size_t j = 0; j < cols; ++j) {
            acc += A[i * cols + j] * x[j];
        }
        y[i] = acc;
    }
}
