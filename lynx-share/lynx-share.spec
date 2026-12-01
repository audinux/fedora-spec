# Status: active
# Tag: Editor, Audio, MIDI, Sequencer
# Type: Standalone
# Category: DAW, MIDI

%define _lto_cflags %{nil}

# This is a JUCE "unity build" style project: the final link combines
# ~190 object files (one of them a single ~37000-line translation unit)
# plus several static libs with full debug info into one executable.
# The default BFD linker takes hours to complete this link and gets
# killed by the Copr build timeout. mold is dramatically faster for
# large, debug-info-heavy C++ binaries, so use it for this package.
%global build_ldflags %{build_ldflags} -fuse-ld=mold

Name: lynx-share
Version: 0.1.32
Release: 3%{?dist}
Summary: Lightweight open-source DAW with the FL Studio workflow: Channel Rack, Piano Roll, Playlist, Mixer and .flp import
License: AGPL-3.0-or-later
URL: https://github.com/Ka1-S/LYNX-SHARE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/Ka1-S/LYNX-SHARE/archive/refs/tags/v%{version}-alpha.tar.gz#/%{name}-%{version}.tar.gz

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
BuildRequires: mold

Requires: open-sans-fonts
Requires: onnxruntime

%description
Lightweight open-source DAW with the FL Studio workflow: Channel Rack, Piano Roll, Playlist, Mixer and .flp import.

%prep
%autosetup -n LYNX-SHARE-%{version}-alpha

# Remove the use of static libs
sed -i -e "/-static-libgcc/d" CMakeLists.txt

# Use system ONNXRuntime
sed -i -e "s|third_party/onnxruntime|/usr/include/onnxruntime|g" CMakeLists.txt

%build

%cmake
%cmake_build

%install

install -m 755 -d %{buildroot}%{_bindir}/
cp -ra %{__cmake_builddir}/LYNX_artefacts/LYNX %{buildroot}/%{_bindir}/

# Install examples
install -m 755 -d %{buildroot}/%{_datadir}/%{name}/demos/
install -m 644 resources/demos/* %{buildroot}/%{_datadir}/%{name}/demos/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/controllers/
install -m 644 resources/controllers/* %{buildroot}/%{_datadir}/%{name}/controllers/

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
%doc README.md CONTRIBUTING.md PRIVACY.md SECURITY.md THIRD_PARTY.md CODE_OF_CONDUCT.md docs/*
%license LICENSE
%{_bindir}/*
%{_datadir}/pixmaps/*
%{_metainfodir}/*
%{_datadir}/mime/applications/*
%{_datadir}/applications/*
/%{_datadir}/%{name}/demos/*
/%{_datadir}/%{name}/controllers/*

%changelog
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
