#
# Conditional build:
%bcond_without	static_libs	# static library
%bcond_without	tests		# unit tests
#
Summary:	Terminal-emulator State Machine library
Summary(pl.UTF-8):	Biblioteka automatu emulatora terminala
Name:		libtsm
Version:	4.8.1
Release:	1
License:	MIT
Group:		Libraries
#Source0Download: https://github.com/kmscon/libtsm/releases
Source0:	https://github.com/kmscon/libtsm/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	0319d36caf263566e43e1da6c5567a75
URL:		https://www.freedesktop.org/wiki/Software/kmscon/libtsm/
BuildRequires:	check-devel >= 0.9.10
BuildRequires:	meson >= 1.1
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	sed >= 4.0
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.5.0
Conflicts:	kmscon-libs < 8
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
TSM is a state machine for DEC VT100-VT520 compatible terminal
emulators. It tries to support all common standards while keeping
compatibility to existing emulators like xterm, gnome-terminal,
konsole, ...

%description -l pl.UTF-8
TSM to automat emulatora terminala zgodnego z DEC VT100-VT520.
Próbuje obsłużyć wszystkie popularne standardy, zachowując
zgodność z istniejącymi emulatorami, takimi jak xterm, gnome-terminal,
konsole...

%package devel
Summary:	Header files for TSM library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki TSM
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Conflicts:	kmscon-devel < 8

%description devel
Header files for TSM library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki TSM.

%package static
Summary:	Static TSM library
Summary(pl.UTF-8):	Statyczna biblioteka TSM
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}
Conflicts:	kmscon-static < 8

%description static
Static TSM library.

%description static -l pl.UTF-8
Statyczna biblioteka TSM.

%prep
%setup -q

%if %{with static_libs}
%{__sed} -i -e '/^libtsm = / s/shared_library/library/' src/tsm/meson.build
%endif

%build
%meson \
	%{!?with_tests:-Dtests=false}

%meson_build

%if %{with tests}
%meson_test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc COPYING NEWS.md README.md
%{_libdir}/libtsm.so.*.*.*
%ghost %{_libdir}/libtsm.so.4

%files devel
%defattr(644,root,root,755)
%{_libdir}/libtsm.so
%{_includedir}/libtsm.h
%{_pkgconfigdir}/libtsm.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libtsm.a
%endif
