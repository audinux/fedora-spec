# Status: active
# Tag: Distortion
# Type: Plugin, Standalone, VST3
# Category: Effect

Name: grm_guitar
Version: 0.8.2
Release: 1%{?dist}
Summary: A physically modelled acoustic guitar. Every string, pick, palm, finger, body and room is a GRM network solved in C++, with a guitar roll that writes notes string by string
License: AGPL-3.0-or-later
URL: https://github.com/innermost47/grm-guitar-vst
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/innermost47/grm-guitar-vst/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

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
BuildRequires: mesa-libGL-devel
BuildRequires: libXcursor-devel
BuildRequires: libcurl-devel
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: gtk3-devel

Requires: license-%{name}

%description
A guitar instrument (VST3 and standalone, built with JUCE) where every part of the sound
and of the playing is a GRM network: the strings, the attack, the palm, the fingers on
the frets, the player's two hands, the body, the pickups and the room.
Several guitars in one plugin, a guitar roll that knows a guitar has six strings, and
hands that refuse what no guitarist can play.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: AGPL-3.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: AGPL-3.0-or-later
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%prep
%autosetup -n grm-guitar-vst-%{version}

sed -i -e "s|PRODUCT_NAME \"GRM Guitar\"|PRODUCT_NAME \"GRM_Guitar\"|g" CMakeLists.txt

%build

%cmake -DGRMG_PORTABLE_CPU=ON
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
cp -ra %{__cmake_builddir}/GRMGuitar_artefacts/Release/Standalone/* %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/GRMGuitar_artefacts/Release/VST3/* %{buildroot}/%{_libdir}/vst3/

%files
%{_bindir}/*

%files -n license-%{name}
%doc README.md
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.2-1
- update to 0.8.2-1

* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.1-1
- update to 0.8.1-1

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.1-1
- update to 0.7.1-1

* Wed Dec 09 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to 0.7.0-1

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-1
- update to 0.6.1-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-1
- update to 0.6.0-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-1
- update to 0.5.0-1

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.3-1
- update to 0.4.3-1

* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.2-1
- update to 0.4.2-1

* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.1-1
- update to 0.4.1-1

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.0-1
- update to 0.4.0-1

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.9-1
- update to 0.3.9-1

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1
- Initial spec file
