# Status: active
# Tag: Distortion
# Type: Plugin, Standalone, VST3, CLAP, LV2
# Category: Effect

Name: grm_monolith
Version: 0.6.4
Release: 1%{?dist}
Summary: A modular physical modeling synthesizer built with cppgrm and JUCE, coupling four vibrating bodies through modal synthesis and Sabine FDN room acoustics
License: AGPL-3.0-or-later
URL: https://github.com/innermost47/grm-monolith
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/innermost47/grm-monolith/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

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
Four vibrating bodies, each struck, plucked, bowed, blown or sung, ring together in a room.
Every body is made of a real material and obeys its own laws; a GRM network solves its
fundamental, its impedance and how much energy it shares with the others. No samples, no
factory sounds: drums, snares, mallets, bells, strings, winds, voices and deep pads are
yours to build from the same physics.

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

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: AGPL-3.0-or-later
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%package -n lv2-%{name}
Summary: LV2 version of %{name}
License: AGPL-3.0-or-later
Requires: license-%{name}

%description -n lv2-%{name}
LV2 version of %{name}

%prep
%autosetup -n grm-monolith-%{version}

sed -i -e "s|PRODUCT_NAME \"GRM Monolith\"|PRODUCT_NAME \"GRM_Monolith\"|g" CMakeLists.txt

%build

%cmake
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
cp -ra %{__cmake_builddir}/GrmMonolith_artefacts/Release/Standalone/* %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/GrmMonolith_artefacts/Release/VST3/* %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra %{__cmake_builddir}/GrmMonolith_artefacts/Release/CLAP/* %{buildroot}/%{_libdir}/clap/

install -m 755 -d %{buildroot}/%{_libdir}/lv2/
cp -ra %{__cmake_builddir}/GrmMonolith_artefacts/Release/LV2/* %{buildroot}/%{_libdir}/lv2/

%files
%{_bindir}/*

%files -n license-%{name}
%doc README.md
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%files -n lv2-%{name}
%{_libdir}/lv2/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.4-1
- update to 0.6.4-1

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.3-1
- update to 0.6.3-1

* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.2-1
- Initial spec file
