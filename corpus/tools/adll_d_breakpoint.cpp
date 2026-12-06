#include <windows.h>

#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>

namespace {

std::uintptr_t g_call_address = 0;
std::uintptr_t g_adll_base = 0;
std::uint8_t g_original_byte = 0;
bool g_hit = false;
std::uintptr_t g_captured_r9 = 0;
std::uintptr_t g_captured_r12 = 0;
std::uintptr_t g_captured_rax = 0;
std::uintptr_t g_captured_global = 0;
std::wstring g_target_module;

void write_result() {
    std::FILE* fp = nullptr;
    const errno_t error = fopen_s(&fp,
        "C:\\Users\\user\\Downloads\\eac\\extract\\adll_d_live_breakpoint.json", "w");
    if (!fp) {
        std::fprintf(stderr, "fopen_s result failed: %d\n", error);
        return;
    }
    std::string module_utf8;
    for (wchar_t ch : g_target_module) {
        if (ch > 0 && ch < 0x80) module_utf8.push_back(static_cast<char>(ch));
    }
    std::fprintf(
        fp,
        "{\n"
        "  \"status\": \"%s\",\n"
        "  \"call_address\": \"0x%llX\",\n"
        "  \"captured_r9_target\": \"0x%llX\",\n"
        "  \"captured_rax\": \"0x%llX\",\n"
        "  \"captured_r12\": \"0x%llX\",\n"
        "  \"captured_global\": \"0x%llX\",\n"
        "  \"target_module\": \"%s\"\n"
        "}\n",
        g_hit ? "hit" : "not_hit",
        static_cast<unsigned long long>(g_call_address),
        static_cast<unsigned long long>(g_captured_r9),
        static_cast<unsigned long long>(g_captured_rax),
        static_cast<unsigned long long>(g_captured_r12),
        static_cast<unsigned long long>(g_captured_global), module_utf8.c_str());
    std::fclose(fp);
}

LONG CALLBACK on_exception(EXCEPTION_POINTERS* info) {
    if (info->ExceptionRecord->ExceptionCode != EXCEPTION_BREAKPOINT ||
        info->ContextRecord->Rip != g_call_address) {
        return EXCEPTION_CONTINUE_SEARCH;
    }

    g_hit = true;
    g_captured_r9 = info->ContextRecord->R9;
    g_captured_rax = info->ContextRecord->Rax;
    g_captured_r12 = info->ContextRecord->R12;
    std::memcpy(&g_captured_global, reinterpret_cast<void*>(g_adll_base + 0xFA540), 8);

    HMODULE target_module = nullptr;
    if (GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS |
                               GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                           reinterpret_cast<LPCWSTR>(g_captured_r9), &target_module)) {
        wchar_t path[MAX_PATH]{};
        const DWORD count = GetModuleFileNameW(target_module, path, MAX_PATH);
        if (count) g_target_module.assign(path, count);
    }

    DWORD old_protect = 0;
    if (!VirtualProtect(reinterpret_cast<void*>(g_call_address), 1, PAGE_EXECUTE_READWRITE,
                        &old_protect)) {
        std::fprintf(stderr, "VirtualProtect restore failed: %lu\n", GetLastError());
        return EXCEPTION_CONTINUE_SEARCH;
    }
    std::memcpy(reinterpret_cast<void*>(g_call_address), &g_original_byte, 1);
    FlushInstructionCache(GetCurrentProcess(),
                          reinterpret_cast<void*>(g_call_address), 1);
    write_result();

    // Skip only the already-captured indirect call; the target was not invoked.
    info->ContextRecord->Rip = g_call_address + 2;
    return EXCEPTION_CONTINUE_EXECUTION;
}

}  // namespace

int main() {
    HMODULE module = LoadLibraryW(
        L"C:\\Users\\user\\Downloads\\eac\\EasyAntiCheat.packed (1).dll");
    if (!module) {
        std::fprintf(stderr, "LoadLibraryW failed: %lu\n", GetLastError());
        return 1;
    }
    g_adll_base = reinterpret_cast<std::uintptr_t>(module);
    const auto export_d = reinterpret_cast<std::uintptr_t>(GetProcAddress(module, "d"));
    if (!export_d) {
        std::fprintf(stderr, "GetProcAddress failed: %lu\n", GetLastError());
        return 1;
    }

    // d entry is the c3 trap; the real body starts at +2. The first computed
    // indirect call is body+0x92, byte-verified as call r9.
    g_call_address = export_d + 2 + 0x92;
    std::memcpy(&g_original_byte, reinterpret_cast<void*>(g_call_address), 1);
    if (g_original_byte != 0x41) {
        std::fprintf(stderr, "unexpected call-site byte: 0x%02X\n", g_original_byte);
        return 1;
    }

    DWORD old_protect = 0;
    if (!VirtualProtect(reinterpret_cast<void*>(g_call_address), 1,
                        PAGE_EXECUTE_READWRITE, &old_protect)) {
        std::fprintf(stderr, "VirtualProtect failed: %lu\n", GetLastError());
        return 1;
    }

    void* registration = AddVectoredExceptionHandler(1, on_exception);
    if (!registration) {
        std::fprintf(stderr, "AddVectoredExceptionHandler failed: %lu\n", GetLastError());
        return 1;
    }

    const std::uint8_t breakpoint = 0xCC;
    std::memcpy(reinterpret_cast<void*>(g_call_address), &breakpoint, 1);
    FlushInstructionCache(GetCurrentProcess(), reinterpret_cast<void*>(g_call_address), 1);

    std::vector<std::uint8_t> input(0x10000, 0);
    using Body = std::uint64_t(__cdecl*)(void*);
    const auto body = reinterpret_cast<Body>(export_d + 2);
    const std::uint64_t result = body(input.data());

    if (RemoveVectoredExceptionHandler(registration) == 0) {
        std::fprintf(stderr, "RemoveVectoredExceptionHandler failed: %lu\n", GetLastError());
        return 1;
    }
    DWORD ignored = 0;
    if (!VirtualProtect(reinterpret_cast<void*>(g_call_address), 1, old_protect, &ignored)) {
        std::fprintf(stderr, "VirtualProtect final restore failed: %lu\n", GetLastError());
        return 1;
    }
    if (!g_hit) write_result();
    std::printf("body_result=0x%llX hit=%d target=0x%llX\n",
                static_cast<unsigned long long>(result), g_hit ? 1 : 0,
                static_cast<unsigned long long>(g_captured_r9));
    return g_hit ? 0 : 2;
}
