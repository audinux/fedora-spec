# Status: active
# Tag: Synthesizer
# Type: Plugin, VST3, CLAP, VST
# Category: Audio, Synthesizer

Name: gearmulator
Version: 2.2.32
Release: 1%{?dist}
Summary: Emulation of classic VA synths of the late 90s/2000s that are based on Motorola 56300 family DSPs 
License: GPL-3.0-or-later
URL: https://github.com/dsp56300/gearmulator
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./gearmulator-source.sh <TAG>
#        ./gearmulator-source.sh 2.2.32

Source0: gearmulator.tar.gz
Source1: gearmulator-source.sh
Patch0: gearmulator-0002-remove-static-flags.patch

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: cairo-devel
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel
BuildRequires: libX11-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: xcb-util-devel
BuildRequires: libXrandr-devel
BuildRequires: xcb-util-cursor-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: libXinerama-devel
BuildRequires: libcurl-devel
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: mesa-libGL-devel
BuildRequires: libXcursor-devel
BuildRequires: gtk3-devel

%description

This project emulates various musical devices that used the Motorola 56300 family DSPs.
The supported plugin formats are VST3 and CLAP.
At the moment, the following synthesizers are supported:
- Osirus: Access Virus A,B,C
- OsTIrus: Access Virus TI/TI2/Snow
- Vavra: Waldorf microQ
- Xenia: Waldorf Microwave II/XT
- Nodal Red 2x: Clavia Nord Lead/Rack 2x
- JE-8086: Roland JP-8000
Some ROM are required to allow these plugins to work.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation for version of %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n vst-%{name}
Summary: VST2 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n vst-%{name}
VST2 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -p1 -n gearmulator

sed -i -e "/-static-libgcc -static-libstdc++/d" source/ronaldo/jade/jadeTestConsole/CMakeLists.txt

%build

%set_build_flags
export LDFLAGS="`pkg-config --libs-only-L jack` $LDFLAGS"
export CXXFLAGS="-include cstdint $CXXFLAGS"

%cmake \
    -Dgearmulator_BUILD_FX_PLUGIN=ON
    
%cmake_build

%install

install -m 755 -d %{buildroot}%{_libdir}/vst3/
install -m 755 -d %{buildroot}%{_libdir}/vst/
install -m 755 -d %{buildroot}%{_libdir}/clap/

cp -ra bin/plugins/Release/VST3/* %{buildroot}/%{_libdir}/vst3/
cp -ra bin/plugins/Release/VST/*  %{buildroot}/%{_libdir}/vst/
cp -ra bin/plugins/Release/CLAP/* %{buildroot}/%{_libdir}/clap/

%files -n license-%{name}
%doc README.md
%license LICENSE.md

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n vst-%{name}
%{_libdir}/vst/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.32-1
- update to 2.2.32-1

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.30-1
- update to 2.2.30-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.29-1
- update to 2.2.29-1

* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.28-1
- update to 2.2.28-1

* Sat Oct 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.27-1
- update to 2.2.27-1

* Mon Sep 21 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.25-1
- update to 2.2.25-1

* Sat Sep 05 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.16-1
- update to 2.2.16-1

* Wed Jul 29 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.9-1
- update to 2.2.9-1

* Tue May 26 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.6-1
- update to 2.2.6-1

* Tue May 26 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.5-1
- update to 2.2.5-1

* Sat May 23 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.4-1
- update to 2.2.4-1

* Mon Apr 06 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.3-1
- update to 2.2.3-1

* Sat Mar 21 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.2-1
- update to 2.2.2-1

* Tue Feb 24 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.4-1
- update to 2.1.4-1

* Sun Feb 22 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.3-1
- update to 2.1.3-1

* Sat Feb 21 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.2-1
- update to 2.1.2-1

* Mon Jan 05 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.1-1
- update to 2.1.1-1

* Sun Dec 28 2025 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to 2.1.0-1

* Mon Dec 22 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.15-1
- update to 2.0.15-1

* Wed Dec 17 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.14-1
- update to 2.0.14-1

* Fri Nov 21 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.12-1
- update to 2.0.12-1

* Thu Oct 02 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.2-1
- update to 2.0.2-1

* Sun Sep 28 2025 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- update to 2.0.0-1

* Tue Mar 11 2025 Yann Collette <ycollette.nospam@free.fr> - 1.4.4-1
- update to 1.4.4-1

* Tue Feb 18 2025 Yann Collette <ycollette.nospam@free.fr> - 1.4.2-1
- update to 1.4.2-1

* Sat Dec 14 2024 Yann Collette <ycollette.nospam@free.fr> - 1.4.1-1
- update to 1.4.1-1

* Tue Nov 19 2024 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to 1.4.0-1

* Fri Nov 01 2024 Yann Collette <ycollette.nospam@free.fr> - 1.3.21-1
- update to 1.3.21-1

* Sun Sep 08 2024 Yann Collette <ycollette.nospam@free.fr> - 1.3.20-1
- update to 1.3.20-1

* Sat Aug 31 2024 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial spec file
