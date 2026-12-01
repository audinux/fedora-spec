# Status: active
# Tag: Synthesizer
# Type: Standalone, Plugin, LV2, CLAP, VST3
# Category: Synthesizer

Name: fsvr
Version: 0.8.5
Release: 2%{?dist}
Summary: Software reconstruction of the 1998 Yamaha FS1R synthesizer
License: GPL-3.0-or-later
URL: https://github.com/musicastudio/FSVR/
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/musicastudio/FSVR/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

# FSVR bundles the clap-wrapper submodule to build its VST3 plugin. By
# default clap-wrapper downloads the VST3 SDK itself at CMake-configure
# time via CPM, which intermittently fails on Copr with network errors.
# Vendor the exact VST3 SDK version clap-wrapper pins (cmake/external/base_sdks.cmake)
# as separate sources instead, so %build never needs network access.
%global vst3sdk_ver 3.8.0_build_66
Source1: https://github.com/steinbergmedia/vst3sdk/archive/v%{vst3sdk_ver}/vst3sdk-%{vst3sdk_ver}.tar.gz
Source2: https://github.com/steinbergmedia/vst3_base/archive/v%{vst3sdk_ver}/vst3_base-%{vst3sdk_ver}.tar.gz
Source3: https://github.com/steinbergmedia/vst3_cmake/archive/v%{vst3sdk_ver}/vst3_cmake-%{vst3sdk_ver}.tar.gz
Source4: https://github.com/steinbergmedia/vst3_pluginterfaces/archive/v%{vst3sdk_ver}/vst3_pluginterfaces-%{vst3sdk_ver}.tar.gz
Source5: https://github.com/steinbergmedia/vst3_public_sdk/archive/v%{vst3sdk_ver}/vst3_public_sdk-%{vst3sdk_ver}.tar.gz

BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: pkgconfig(jack)
BuildRequires: lv2-devel
BuildRequires: alsa-lib-devel
BuildRequires: libX11-devel
BuildRequires: libglvnd-devel
BuildRequires: desktop-file-utils

Requires: license-%{name}
Requires: common-%{name}

%description
FSVR, Formant Synthesizer Virtual Rack, is a software reconstruction of the Yamaha FS1R as a plugin
and a console synth: its firmware logic rewritten in C++ from the decompiled ROM, four parts,
32 channels, the filter, both LFOs, pan, the three effect blocks, performances and Fseq playback.
CLAP, VST3, VST2 and standalone, with an editor for every parameter the unit has, a bank manager
for your own .syx libraries and Import Audio for Fseqs.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n common-%{name}
Summary: Common data files for %{name}
License: GPL-3.0-or-later

%description -n common-%{name}
Common data files for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Requires: common-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n vst-%{name}
Summary: VST2 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Requires: common-%{name}

%description -n vst-%{name}
VST2 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Requires: common-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n FSVR-%{version}

# Assemble the vendored VST3 SDK so clap-wrapper finds it locally instead
# of downloading it (see Source1-5 comment above).
mkdir -p vst3sdk/base vst3sdk/cmake vst3sdk/pluginterfaces vst3sdk/public.sdk
tar -xf %{SOURCE1} --strip-components=1 -C vst3sdk
tar -xf %{SOURCE2} --strip-components=1 -C vst3sdk/base
tar -xf %{SOURCE3} --strip-components=1 -C vst3sdk/cmake
tar -xf %{SOURCE4} --strip-components=1 -C vst3sdk/pluginterfaces
tar -xf %{SOURCE5} --strip-components=1 -C vst3sdk/public.sdk

%build

%set_build_flags
export CXXFLAGS=`echo $CXXFLAGS | sed -e "s/-Werror=format-security//g"`
export CFLAGS=`echo $CFLAGS | sed -e "s/-Werror=format-security//g"`
export LDFLAGS="`pkg-config --libs-only-L jack` $LDFLAGS"

%cmake -DFSVR_BUILD_PLUGIN=ON -DCLAP_WRAPPER_DOWNLOAD_DEPENDENCIES=OFF -DVST3_SDK_ROOT="%{_builddir}/FSVR-%{version}/vst3sdk"
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 bin/Standalone/FSVR %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/presets/
cp -ra presets/* %{buildroot}/%{_datadir}/%{name}/presets/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra bin/CLAP/* %{buildroot}/%{_libdir}/clap/

install -m 755 -d %{buildroot}/%{_libdir}/vst/
cp -ra bin/VST2/* %{buildroot}/%{_libdir}/vst/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra bin/VST3/* %{buildroot}/%{_libdir}/vst3/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
install -m 644 icon.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
cat > %{buildroot}%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{name}
Exec=FSVR
Icon=%{name}
Comment=Software reconstruction of the 1998 Yamaha FS1R synthesizer
Terminal=false
Type=Application
Categories=AudioVideo;Audio;Music;
EOF

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%{_bindir}/*
%{_datadir}/applications/*
%{_datadir}/icons/hicolor/scalable/apps/*

%files -n license-%{name}
%doc README.md NOTICE.md docs/*
%license LICENSE
%{_datadir}/%{name}/presets/*

%files -n common-%{name}
%{_datadir}/%{name}/presets/*

%files -n vst-%{name}
%{_libdir}/vst/*

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.5-2
- Vendor the VST3 SDK (pinned to the version bundled clap-wrapper expects)
  instead of letting clap-wrapper download it via CPM at configure time;
  this was causing intermittent build failures on Copr (network errors
  reaching github.com during CMake configure)

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.5-1
- update to 0.8.5-1

* Tue Oct 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.4-1
- update to 0.8.4-1

* Fri Oct 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.3-1
- update to 0.8.3-1

* Wed Oct 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.2-1
- Initial spec
