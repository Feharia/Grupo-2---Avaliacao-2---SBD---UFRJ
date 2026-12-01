#include <cstdlib>
__attribute__((noinline)) void leak() { void* p = std::malloc(1337); asm volatile("" : : "r"(p) : "memory"); }
int main() { leak(); }
