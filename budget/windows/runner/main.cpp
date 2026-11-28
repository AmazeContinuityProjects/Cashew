#include <flutter/dart_project.h>
#include <flutter/flutter_view_controller.h>
#include <windows.h>

#include "flutter_window.h"
#include "utils.h"

int APIENTRY wWinMain(_In_ HINSTANCE instance, _In_opt_ HINSTANCE prev,
                      _In_ wchar_t *command_line, _In_ int show_command) {
  // Attach to console when present (e.g., 'flutter run') or create a
  // new console when running with a debugger.
  if (!::AttachConsole(ATTACH_PARENT_PROCESS) && ::IsDebuggerPresent()) {
    CreateAndAttachConsole();
  }

  // Initialize COM, so that it is available for use in the library and/or
  // plugins.
  ::CoInitializeEx(nullptr, COINIT_APARTMENTTHREADED);

  // Single-instance handling: if an existing Cashew window is running,
  // forward protocol / app link arguments via WM_COPYDATA and bring it to front.
  HWND existing_window = ::FindWindow(L"FLUTTER_RUNNER_WIN32_WINDOW", L"Cashew");
  if (existing_window != nullptr) {
    int argc = 0;
    wchar_t** argv = ::CommandLineToArgvW(::GetCommandLineW(), &argc);
    if (argv != nullptr && argc > 1) {
      std::wstring arg(argv[1]);
      ::LocalFree(argv);

      int size_needed = ::WideCharToMultiByte(CP_UTF8, 0, arg.c_str(), (int)arg.size(), NULL, 0, NULL, NULL);
      std::string link(size_needed, 0);
      ::WideCharToMultiByte(CP_UTF8, 0, arg.c_str(), (int)arg.size(), &link[0], size_needed, NULL, NULL);

      COPYDATASTRUCT cds = { 0 };
      cds.dwData = WM_USER + 2;  // APPLINK_MSG_ID
      cds.cbData = static_cast<DWORD>(link.size() + 1);
      cds.lpData = static_cast<PVOID>(const_cast<char*>(link.c_str()));

      ::SendMessage(existing_window, WM_COPYDATA, reinterpret_cast<WPARAM>(existing_window), reinterpret_cast<LPARAM>(&cds));
    } else if (argv != nullptr) {
      ::LocalFree(argv);
    }

    if (::IsIconic(existing_window)) {
      ::ShowWindow(existing_window, SW_RESTORE);
    } else {
      ::ShowWindow(existing_window, SW_SHOW);
    }
    ::SetWindowPos(existing_window, HWND_TOP, 0, 0, 0, 0, SWP_SHOWWINDOW | SWP_NOSIZE | SWP_NOMOVE);
    ::SetForegroundWindow(existing_window);

    ::CoUninitialize();
    return EXIT_SUCCESS;
  }

  flutter::DartProject project(L"data");

  std::vector<std::string> command_line_arguments =
      GetCommandLineArguments();

  project.set_dart_entrypoint_arguments(std::move(command_line_arguments));

  FlutterWindow window(project);
  Win32Window::Point origin(10, 10);
  Win32Window::Size size(1280, 720);
  if (!window.Create(L"Cashew", origin, size)) {
    return EXIT_FAILURE;
  }
  window.SetQuitOnClose(true);

  ::MSG msg;
  while (::GetMessage(&msg, nullptr, 0, 0)) {
    ::TranslateMessage(&msg);
    ::DispatchMessage(&msg);
  }

  ::CoUninitialize();
  return EXIT_SUCCESS;
}
