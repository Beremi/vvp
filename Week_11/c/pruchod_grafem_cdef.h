/* Kopie deklarace z pruchod_grafem.h BEZ direktiv preprocesoru (#include, #ifndef, ...).
   ffi.cdef() v knihovně cffi direktivy neumí zpracovat; typy int32_t a size_t zná sám. */
size_t reachable_in_n_steps(const int32_t *edges, size_t m, size_t n_steps,
                            int32_t *reachable_vertices, size_t reachable_capacity);
