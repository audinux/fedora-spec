# Status: active
# Tag: Jack, Alsa
# Type: Plugin, Standalone, VST3, LV2, CLAP
# Category: Audio, Synthesizer

Name: obxf
Version: 1.1.0
Release: 3%{?dist}
Summary: OB-Xf is a continuation and modernatization of the last open source release of OB-Xd by 2DaT and later discoDSP
License: GPL-3.0-only
URL: https://github.com/surge-synthesizer/OB-Xf
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./obxf-source.sh <TAG>
#        ./obxf-source.sh v1.1.0

Source0: OB-Xf.tar.gz
Source1: obxf-source.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: chrpath
BuildRequires: patchelf
BuildRequires: fmt-devel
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

Requires: license-%{name}

%description
OB-Xf is a continuation of the last open source version of OB-Xd by 2DaT and later discoDSP,
bringing together several efforts going on in the audio space and combining them inside
the Surge Synth Team infrastructure.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-only

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-only
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n lv2-%{name}
Summary: LV2 version of %{name}
License: GPL-3.0-only
Requires: license-%{name}

%description -n lv2-%{name}
LV2 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-only
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n OB-Xf

%build

%set_build_flags

export CXXFLAGS=`echo $CXXFLAGS | sed -e "s/-Werror=redundant-move//g"`

%cmake -DGIT_COMMIT_HASH="00000000" \
       -DCMAKE_EXE_LINKER_FLAGS="-fuse-ld=mold" \
       -DCMAKE_SHARED_LINKER_FLAGS="-fuse-ld=mold" \
       -DCMAKE_MODULE_LINKER_FLAGS="-fuse-ld=mold"

%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
cp -ra %{__cmake_builddir}/OB-Xf_artefacts/Standalone/* %{buildroot}/%{_bindir}/
chrpath --delete `find %{buildroot}/usr/bin/ -executable -type f`
patchelf --set-rpath '$ORIGIN/../%{_lib}/obxf/' `find %{buildroot}/usr/bin/ -executable -type f`

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/OB-Xf_artefacts/VST3/* %{buildroot}/%{_libdir}/vst3/
chrpath --delete `find %{buildroot}/usr/%{_lib}/vst3/ -name "*.so"`
patchelf --set-rpath '$ORIGIN/../%{_lib}/obxf/' `find %{buildroot}/usr/%{_lib}/vst3/ -name "*.so"`

install -m 755 -d %{buildroot}/%{_libdir}/lv2/
cp -ra %{__cmake_builddir}/OB-Xf_artefacts/LV2/* %{buildroot}/%{_libdir}/lv2/
chrpath --delete `find %{buildroot}/usr/%{_lib}/lv2/ -name "*.so"`
patchelf --set-rpath '$ORIGIN/../%{_lib}/obxf/' `find %{buildroot}/usr/%{_lib}/lv2/ -name "*.so"`

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra %{__cmake_builddir}/OB-Xf_artefacts/CLAP/* %{buildroot}/%{_libdir}/clap/
chrpath --delete `find %{buildroot}/usr/%{_lib}/clap/ -name "*.clap"`
patchelf --set-rpath '$ORIGIN/../%{_lib}/obxf/' `find %{buildroot}/usr/%{_lib}/clap/ -name "*.clap"`

install -m 755 -d %{buildroot}/%{_libdir}/obxf/
install -m 755 %{__cmake_builddir}/libs/fmt/libfmt.so %{buildroot}%{_libdir}/obxf/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/patches/
cp -ra assets/installer/Surge\ Synth\ Team/OB-Xf/Patches/* %{buildroot}/%{_datadir}/%{name}/patches/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/themes/
cp -ra assets/installer/Surge\ Synth\ Team/OB-Xf/Themes/* %{buildroot}/%{_datadir}/%{name}/themes/

%files
%{_bindir}/*

%files -n license-%{name}
%doc README.md
%license LICENSE
%{_libdir}/obxf/*
%{_datadir}/%{name}/patches/*
%{_datadir}/%{name}/themes/*

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n lv2-%{name}
%{_libdir}/lv2/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-3
- update to 1.1.0-3

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to 1.1.0-1

* Sun Mar 29 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to 1.0.3-1

* Thu Mar 26 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to 1.0.2-1

* Tue Mar 24 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to 1.0.1-1

* Mon Aug 04 2025 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- Try to fix a dependency problem

* Fri Aug 01 2025 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial spec file
