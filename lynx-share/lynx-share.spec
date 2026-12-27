# Status: active
# Tag: Editor, Audio, MIDI, Sequencer
# Type: Standalone
# Category: DAW, MIDI

%define _lto_cflags %{nil}
%global debug_package %{nil}

# This is a JUCE "unity build" style project: the final link combines
# ~190 object files (one of them a single ~37000-line translation unit)
# plus several static libs with full debug info into one executable.
# The default BFD linker is far too slow for this (multi-hour link,
# killed by the Copr build timeout). mold was tried first but mold 3.0.0
# (shipped in Fedora rawhide) hangs for hours on this exact link, while
# mold 2.41.0 (Fedora 45) completes it fine - a known mold regression
# with large/debug-heavy C++ binaries (see rui314/mold#1426, #1503).
# lld is a more mature, stable choice for this workload and doesn't
# show the same hang/regression, so use it instead.
%global build_ldflags %{build_ldflags} -fuse-ld=lld

Name: lynx-share
Version: 0.1.35.1
Release: 6%{?dist}
Summary: Lightweight open-source DAW with the FL Studio workflow: Channel Rack, Piano Roll, Playlist, Mixer and .flp import
License: AGPL-3.0-or-later
URL: https://github.com/Ka1-S/LYNX-SHARE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/Ka1-S/LYNX-SHARE/archive/refs/tags/v%{version}-beta.tar.gz#/%{name}-%{version}.tar.gz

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
BuildRequires: onnxruntime-devel
BuildRequires: desktop-file-utils
BuildRequires: lld
BuildRequires: xorg-x11-server-Xvfb

Requires: open-sans-fonts
Requires: onnxruntime
Requires: license-%{name}

%description
Lightweight open-source DAW with the FL Studio workflow: Channel Rack, Piano Roll, Playlist, Mixer and .flp import.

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
%autosetup -n LYNX-SHARE-%{version}-beta

# Remove the use of static libs
sed -i -e "/-static-libgcc/d" CMakeLists.txt
sed -i -e "s|-static-libstdc++ -static-libgcc||g" cmake/LynxPlugins.cmake

# Use system ONNXRuntime
sed -i -e "s|third_party/onnxruntime|/usr/include/onnxruntime|g" CMakeLists.txt

%build

%define X_display ":98"
#############################################
### Launch a virtual framebuffer X server ###
#############################################
export DISPLAY=%{X_display}
Xvfb %{X_display} >& Xvfb.log &
trap "kill $! || true" EXIT
sleep 10

%cmake -DLYNX_BUILD_PLUGINS=ON \
       -DLYNX_BUILD_TESTS=OFF \
       -DLYNX_BUILD_TOOLS=OFF \
       -DLYNX_LTO=OFF
# The LV2 targets run a JUCE helper (lynx_lv2_helper) as a POST_BUILD step to
# generate each plugin's .ttl manifest; that helper instantiates the plugin's
# editor, which needs a real (or virtual) display. Without one, editor
# construction for at least the Helix-based editor (LYNX-Wavecoil) misbehaves
# and crashes with an out-of-bounds array access. Run the build under Xvfb so
# a display is always available.
%cmake_build

%install

install -m 755 -d %{buildroot}%{_bindir}/
cp -ra %{__cmake_builddir}/LYNX_artefacts/LYNX %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra %{__cmake_builddir}/plugins/*.vst3 %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra %{__cmake_builddir}/plugins/*.clap %{buildroot}/%{_libdir}/clap/

install -m 755 -d %{buildroot}/%{_libdir}/lv2/
cp -ra %{__cmake_builddir}/plugins/*.lv2 %{buildroot}/%{_libdir}/lv2/

# LYNX-Apex-Limiter.lv2
# LYNX-Duoloom.lv2
# LYNX-FM10.lv2
# LYNX-Wavecoil.lv2
# LYNX-Crest-Compressor.lv2
# LYNX-Facet-EQ.lv2
# LYNX-Model.lv2
# LYNX-Tune.lv2
# LYNX-Atrium.lv2
# LYNX-Echoform.lv2
# LYNX-Fourfold.lv2

# 'LYNX Atrium.vst3'
# 'LYNX Echoform.vst3'
# 'LYNX Fourfold.vst3'
# 'LYNX Apex Limiter.vst3'
# 'LYNX Duoloom.vst3'
# 'LYNX FM10.vst3'
# 'LYNX Wavecoil.vst3'
# 'LYNX Crest Compressor.vst3'
# 'LYNX Facet EQ.vst3'
# 'LYNX Model.vst3'
# 'LYNX Tune.vst3'

# 'LYNX Plugins.clap'

# Install examples
install -m 755 -d %{buildroot}/%{_datadir}/%{name}/demos/
install -m 644 resources/demos/* %{buildroot}/%{_datadir}/%{name}/demos/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/controllers/
install -m 644 resources/controllers/* %{buildroot}/%{_datadir}/%{name}/controllers/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/physmod/
install -m 644 resources/physmod/* %{buildroot}/%{_datadir}/%{name}/physmod/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/jsfx/
cp -ra resources/jsfx/* %{buildroot}/%{_datadir}/%{name}/jsfx/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
cp resources/LYNX.ico %{buildroot}/%{_datadir}/pixmaps/lynx.ico

# Write appdata file
install -m 755 -d %{buildroot}/%{_metainfodir}/
install -m 644 resources/linux/com.lynx_share.LYNX.appdata.xml %{buildroot}/%{_metainfodir}/

# Write mime file
install -m 755 -d %{buildroot}/%{_datadir}/mime/applications/
install -m 644 resources/linux/lynx-mime.xml %{buildroot}/%{_datadir}/mime/applications/

# Write desktop file
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 resources/linux/lynx.desktop %{buildroot}/%{_datadir}/applications/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/lynx.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/lynx.desktop

%files
%{_bindir}/*
%{_datadir}/pixmaps/*
%{_metainfodir}/*
%{_datadir}/mime/applications/*
%{_datadir}/applications/*
%{_datadir}/%{name}/demos/*
%{_datadir}/%{name}/controllers/*
%{_datadir}/%{name}/jsfx/*
%{_datadir}/%{name}/physmod/*

%files -n license-%{name}
%doc README.md CONTRIBUTING.md PRIVACY.md SECURITY.md THIRD_PARTY.md CODE_OF_CONDUCT.md docs/*
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%files -n lv2-%{name}
%{_libdir}/lv2/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.35.1-1
- update to 0.1.35.1-1

* Mon Dec 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.34-1
- update to 0.1.34-1

* Sat Dec 05 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.33-1
- update to 0.1.33-1

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-6
- Fix the actual upstream bug behind the LYNX-Wavecoil crash seen under
  Xvfb: src/ui/HelixEditor.cpp declares macros[]/macroHandle[] as fixed
  std::array<..., 4>, but fills them in a loop bounded by
  w::macroCount == 8 (macros 5-8 were added later without resizing these
  arrays), causing an out-of-bounds std::array::operator[] assertion
  failure during LV2 manifest generation. Patch both arrays to size from
  w::macroCount instead of the stale literal 4.
- Launch Xvfb directly (background + DISPLAY env) instead of wrapping
  %%cmake_build with xvfb-run -a, which didn't play well with
  %%cmake_build's multi-line expansion.

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-5
- Build under xvfb-run: the LV2 targets' POST_BUILD manifest helper
  (JUCE's lynx_lv2_helper) instantiates each plugin's editor, and
  without a display the Helix-based editor (LYNX-Wavecoil) crashes
  with an out-of-bounds array access. A virtual display fixes this.
  The "ALSA ... open /dev/snd/seq failed" messages seen in build logs
  are harmless and unrelated (no audio hardware in the build chroot).

* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-4
- Switch from mold to lld for the final link: mold 3.0.0 (Fedora
  rawhide) hangs for hours on the final LYNX link while mold 2.41.0
  (Fedora 45) completes it fine, a known mold regression with large
  debug-info-heavy C++ binaries; lld doesn't show this issue

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-3
- Fix the mold linker override: %%__global_ldflags is not actually used
  to build %%build_ldflags on current Fedora, so the previous -fuse-ld=mold
  was never applied to the link. Override %%build_ldflags directly instead.

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-2
- Use the mold linker (-fuse-ld=mold) to fix multi-hour final link step
  timing out on Copr during the final executable link

* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.32-1
- update to 0.1.32-1

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.31.2-1
- update to 0.1.31.2-1

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.31-1
- update to 0.1.31-1

* Sun Nov 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.30-1
- update to 0.1.30-1

* Sun Nov 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.29-1
- update to 0.1.29-1

* Fri Nov 13 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.27-1
- update to 0.1.27-1

* Thu Nov 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.26-1
- update to 0.1.26-1

* Mon Nov 09 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.25-1
- update to 0.1.25-1

* Fri Nov 06 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.24-1
- Initial spec file
