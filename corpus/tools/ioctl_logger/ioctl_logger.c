#include <windows.h>
#include <winternl.h>
#include <stdio.h>
#include <stdint.h>
#include <stdarg.h>
#include "MinHook.h"

#pragma comment(lib, "ntdll.lib")

#define LOG_PATH "C:\\Users\\user\\Downloads\\eac\\traces\\eac_ioctl_log.txt"

typedef BOOL (WINAPI *DeviceIoControl_t)(
    HANDLE, DWORD, LPVOID, DWORD, LPVOID, DWORD, LPDWORD, LPOVERLAPPED);

static DeviceIoControl_t g_original = NULL;
static HANDLE g_log = INVALID_HANDLE_VALUE;
static CRITICAL_SECTION g_lock;

typedef struct _OBJECT_NAME_INFORMATION {
    UNICODE_STRING Name;
} OBJECT_NAME_INFORMATION, *POBJECT_NAME_INFORMATION;

#ifndef ObjectNameInformation
#define ObjectNameInformation 1
#endif

static void log_line(const char *fmt, ...) {
    if (g_log == INVALID_HANDLE_VALUE) return;
    char buf[2048];
    va_list args;
    va_start(args, fmt);
    int len = vsnprintf(buf, sizeof(buf), fmt, args);
    va_end(args);
    if (len <= 0) return;
    EnterCriticalSection(&g_lock);
    DWORD written;
    WriteFile(g_log, buf, len, &written, NULL);
    FlushFileBuffers(g_log);
    LeaveCriticalSection(&g_lock);
}

static int is_eac_device(HANDLE h) {
    if (!h || h == INVALID_HANDLE_VALUE) return 0;
    ULONG size = 512;
    BYTE buffer[512];
    ULONG ret = 0;
    NTSTATUS status = NtQueryObject(h, ObjectNameInformation, buffer, size, &ret);
    if (status != 0) return 0;
    POBJECT_NAME_INFORMATION info = (POBJECT_NAME_INFORMATION)buffer;
    if (!info->Name.Buffer || !info->Name.Length) return 0;
    char name[256] = {0};
    int n = WideCharToMultiByte(CP_UTF8, 0, info->Name.Buffer,
                                info->Name.Length / sizeof(WCHAR),
                                name, sizeof(name) - 1, NULL, NULL);
    if (n <= 0) return 0;
    return strstr(name, "EasyAntiCheat") != NULL;
}

static void hex_dump(const void *data, DWORD size, char *out, size_t out_size) {
    const BYTE *p = (const BYTE *)data;
    size_t pos = 0;
    DWORD limit = size > 256 ? 256 : size;
    for (DWORD i = 0; i < limit && pos + 4 < out_size; i++) {
        pos += snprintf(out + pos, out_size - pos, "%02X ", p[i]);
    }
    if (size > limit && pos + 4 < out_size) {
        snprintf(out + pos, out_size - pos, "...");
    }
}

static BOOL WINAPI hook_DeviceIoControl(
    HANDLE hDevice,
    DWORD dwIoControlCode,
    LPVOID lpInBuffer,
    DWORD nInBufferSize,
    LPVOID lpOutBuffer,
    DWORD nOutBufferSize,
    LPDWORD lpBytesReturned,
    LPOVERLAPPED lpOverlapped) {

    if (is_eac_device(hDevice)) {
        char in_hex[1024] = {0};
        if (lpInBuffer && nInBufferSize) {
            hex_dump(lpInBuffer, nInBufferSize, in_hex, sizeof(in_hex));
        }
        log_line("[IOCTL] code=0x%08X in=%lu out=%lu inbuf=%s\n",
                 dwIoControlCode, nInBufferSize, nOutBufferSize, in_hex);
    }

    BOOL result = g_original(hDevice, dwIoControlCode, lpInBuffer, nInBufferSize,
                             lpOutBuffer, nOutBufferSize, lpBytesReturned, lpOverlapped);

    if (is_eac_device(hDevice) && lpOutBuffer && nOutBufferSize && lpBytesReturned) {
        char out_hex[1024] = {0};
        hex_dump(lpOutBuffer, *lpBytesReturned, out_hex, sizeof(out_hex));
        log_line("[IOCTL] code=0x%08X result=%d returned=%lu outbuf=%s\n",
                 dwIoControlCode, result, *lpBytesReturned, out_hex);
    }
    return result;
}

static DWORD WINAPI logger_thread(LPVOID lpParam) {
    g_log = CreateFileA(LOG_PATH, GENERIC_WRITE, FILE_SHARE_READ, NULL,
                        CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL);
    return 0;
}

BOOL APIENTRY DllMain(HMODULE hModule, DWORD reason, LPVOID reserved) {
    switch (reason) {
    case DLL_PROCESS_ATTACH:
        InitializeCriticalSection(&g_lock);
        CreateThread(NULL, 0, logger_thread, NULL, 0, NULL);
        MH_Initialize();
        MH_CreateHook(&DeviceIoControl, &hook_DeviceIoControl, (LPVOID *)&g_original);
        MH_EnableHook(&DeviceIoControl);
        break;
    case DLL_PROCESS_DETACH:
        MH_DisableHook(&DeviceIoControl);
        MH_Uninitialize();
        if (g_log != INVALID_HANDLE_VALUE) CloseHandle(g_log);
        DeleteCriticalSection(&g_lock);
        break;
    }
    return TRUE;
}
