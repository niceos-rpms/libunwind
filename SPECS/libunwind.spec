Name:           libunwind
Version:        1.8.2
Release:        1%{?dist}
Summary:        A library for determining the call stack of programs
Summary(ru):    Библиотека для определения стека вызовов в программах

License:        X11
URL:            https://www.nongnu.org/libunwind/
Source0:        https://github.com/libunwind/libunwind/releases/download/v%{version}/libunwind-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make

%description
libunwind provides an API for call-stack unwinding in C/C++ programs. It is
useful for debugging, profiling, and exception handling across multiple
architectures and operating systems.

%description -l ru
libunwind предоставляет API для разворачивания стека вызовов в программах на C/C++.
Это полезно для отладки, профилирования и обработки исключений. Библиотека
поддерживает разные архитектуры и ОС, обеспечивая переносимость кода.

%package        devel
Summary:        Development files for libunwind
Summary(ru):    Файлы разработки для libunwind
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files, static libraries and pkg-config files for developing applications
using libunwind.

%description -l ru -n %{name}-devel
Заголовочные файлы, статические библиотеки и pkg-config для разработки приложений,
использующих libunwind.

%prep
%autosetup -n %{name}-%{version}

%build
# RU: Собираем только нативную разрядность для NiceOS (без /usr/lib32).
# EN: Build only native ABI for NiceOS (no /usr/lib32).
%configure --disable-silent-rules
%make_build

%install
%make_install

find %{buildroot} -name '*.la' -delete
rm -rf %{buildroot}%{_libexecdir}/libunwind

%check
# RU: Тестового набора, не требующего специфичного окружения, в сборке не запускаем.
# EN: No test suite suitable for the build environment is executed.

%ldconfig_scriptlets

%files
%{_libdir}/libunwind*.so.*

%files -n %{name}-devel
%{_includedir}/*unwind*
%{_libdir}/libunwind*.a
%{_libdir}/libunwind*.so
%{_libdir}/pkgconfig/libunwind*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.8.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
