# Status: active
# Tag: Jack, Alsa, Distortion
# Type: Plugin, Standalone, VST3, CLAP
# Category: Effect 

Name: fire
Version: 2.1.1
Release: 2%{?dist}
Summary: This is a distortion plugin developed by Wings
License: GPL-2.0-or-later
URL: https://github.com/jerryuhoo/Fire
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

#CMake Error at cmake-overrides/JuceCallbackSafety.cmake:13 (message):
#  Fire's JUCE safety patch requires pinned revision
#  be29c81492b6151c8ea8d14c840e1311963b3a83; initialise submodules or review
#  the patch before upgrading JUCE.
#Call Stack (most recent call first):
#  cmake-overrides/JuceCallbackSafety.cmake:34 (fire_apply_juce_callback_safety)
#  CMakeLists.txt:53 (include)
  
# Usage: ./fire-source.sh <TAG>
#        ./fire-source.sh v2.1.1

Source0: Fire.tar.gz
Source1: fire-source.sh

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
This is a multi-band distortion plugin 『Fire』.
It can be used in DAWs which supports AU and Vst3 plugins such
as Ableton Live, Fl Studio, etc.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-2.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-2.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n Fire

sed -i -e "/JuceCallbackSafety/d" CMakeLists.txt
sed -i -e "/include(Tests)/d" CMakeLists.txt
sed -i -e "/include(Benchmarks)/d" CMakeLists.txt

%build

%cmake -DFIRE_INSTALL_PLUGINS_DEFAULT=OFF
%cmake_build

%install

install -m 755 -d %{buildroot}%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/Fire_artefacts/VST3/* %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}%{_libdir}/clap/
cp -ra %{__cmake_builddir}/Fire_artefacts/CLAP/* %{buildroot}/%{_libdir}/clap/

%files -n license-%{name}
%doc README.md
%license LICENSE.md

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Sat Dec 12 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.1-2
- update to 2.1.1-2

* Sun Nov 15 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-2
- update to 2.1.0-2

* Tue Oct 06 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-2
- update to 2.0.0-2

* Sat Oct 18 2025 Yann Collette <ycollette.nospam@free.fr> - 1.5.0-2
- update to 1.5.0-2

* Sat Sep 20 2025 Yann Collette <ycollette.nospam@free.fr> - 1.5.0b-2
- update to 1.5.0b-2

* Fri Aug 29 2025 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-2
- update to 1.0.2-2 - remove unused dep

* Sat Jul 05 2025 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to 1.0.2-1

* Thu May 23 2024 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to 1.0.1-1

* Sun Jan 01 2023 Yann Collette <ycollette.nospam@free.fr> - 0.9.9-1
- update to 0.9.9-1

* Mon Jul 04 2022 Yann Collette <ycollette.nospam@free.fr> - 0.9.8-1
- Initial spec file
