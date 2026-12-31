# Status: active
# Tag: Modular
# Type: Standalone
# Category: Audio, Video, Synthesizer
# Screenshot: infinite.png

Name: infinite
Version: 2.5.1
Release: 4%{?dist}
Summary: Infinite is a node-based audiovisual workstation — real-time GPU video compositing, procedural 3D geometry, modular synths, DSP, and VST3 plugin hosting
License: MIT
URL: https://n1m21n.github.io/Infinite
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./infinite-source.sh <TAG>
#        ./infinite-source.sh v2.5.1

Source0: Infinite.tar.gz
Source1: https://github.com/n1m21n/Infinite/releases/download/v%{version}/Field_Language_Manual.pdf
Source2: https://github.com/n1m21n/Infinite/releases/download/v%{version}/Infinite_Headless_User_Guide.pdf
Source3: https://github.com/n1m21n/Infinite/releases/download/v%{version}/Infinite_Node_Reference_Manual.pdf
Source4: infinite-source.sh
Patch0: infinite-0001-devendor.patch
Patch1: infinite-0002-add-missing-cstdint-header.patch
Patch2: infinite-0003-put-resources-in-share-directory.patch
Patch3: infinite-0004-fix-font-paths.patch

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: git
BuildRequires: libxkbcommon-devel
BuildRequires: wayland-devel
BuildRequires: (ffmpeg-devel or ffmpeg-free-devel)
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel
BuildRequires: alsa-lib-devel
BuildRequires: libXrandr-devel
BuildRequires: libXinerama-devel
BuildRequires: libXcursor-devel
BuildRequires: libXi-devel
BuildRequires: flac-devel
BuildRequires: libglvnd-devel
BuildRequires: desktop-file-utils

Requires: rsms-inter-fonts
Requires: wqy-zenhei-fonts
Requires: google-noto-sans-cjk-fonts
Requires: dejavu-sans-fonts
Requires: kdialog

%description
A unified node-based audiovisual modular workstation for macOS, Windows, and Linux.
Real-time GPU image/video compositing, procedural 3D geometry and physics, and a full
modular synthesizer rack with native AU and VST3 plugin hosting — all interconnected
through a universal modulation graph.
Most nodes do one fixed thing; Field, Infinite's embedded programming language,
lets you write what a node does instead.

%prep
%autosetup -p1 -n Infinite

%build

%set_build_flags

export CXXFLAGS="-include cstdint $CXXFLAGS"

%cmake -DCMAKE_EXE_LINKER_FLAGS="-Wl,-rpath,'\$ORIGIN/../%{_lib}/Infinite' $LDFLAGS"
%cmake_build

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 %{__cmake_builddir}/Infinite %{buildroot}/%{_bindir}/
install -m 755 %{__cmake_builddir}/infinite-vst3-scanner %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/Infinite/
%ifarch x86_64
install -m 755 %{__cmake_builddir}/_deps/onnxruntime_linux-src/runtimes/linux-x64/native/libonnxruntime.so.1 %{buildroot}/%{_libdir}/Infinite/
%endif
%ifarch aarch64
install -m 755 %{__cmake_builddir}/_deps/onnxruntime_linux-src/runtimes/linux-arm64/native/libonnxruntime.so.1 %{buildroot}/%{_libdir}/Infinite/
%endif

# Install bundle
install -m 755 -d %{buildroot}/%{_datadir}/infinite/fonts/
install -m 644 ./external/fonts/Inter/*.ttf %{buildroot}/%{_datadir}/infinite/fonts/
install -m 644 ./external/fonts/GeistMono/*.ttf %{buildroot}/%{_datadir}/infinite/fonts/
install -m 644 ./external/fonts/Noto/*.otf %{buildroot}/%{_datadir}/infinite/fonts/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/icons/
install -m 644 ./external/icons/Infinite/infinite-glyphs.ttf %{buildroot}/%{_datadir}/infinite/icons/
install -m 644 ./assets/icon_1024.png %{buildroot}/%{_datadir}/infinite/icons/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/examples/
cp -ra ./assets/examples/* %{buildroot}/%{_datadir}/infinite/examples/
cp -ra ./tests/render3d    %{buildroot}/%{_datadir}/infinite/examples/
cp -ra ./tests/render      %{buildroot}/%{_datadir}/infinite/examples/
cp -ra ./tests/headless    %{buildroot}/%{_datadir}/infinite/examples/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/models/
install -m 644 ./assets/models/*.onnx %{buildroot}/%{_datadir}/infinite/models/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/lang/
cp -ra ./resources/lang/* %{buildroot}/%{_datadir}/infinite/lang/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/drumkits/
cp -ra ./assets/drumkits/* %{buildroot}/%{_datadir}/infinite/drumkits/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/plugin/
cp -ra ./assets/plugin/* %{buildroot}/%{_datadir}/infinite/plugin/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/templates/
cp -ra ./assets/templates/* %{buildroot}/%{_datadir}/infinite/templates/

install -m 755 -d %{buildroot}/%{_datadir}/infinite/starter-profile/
cp -ra ./resources/starter-profile/* %{buildroot}/%{_datadir}/infinite/starter-profile/

# Install PDf
install -m 755 -d %{buildroot}/%{_datadir}/infinite/docs/
install -m 644 %{SOURCE1} %{buildroot}/%{_datadir}/infinite/docs/
install -m 644 %{SOURCE2} %{buildroot}/%{_datadir}/infinite/docs/
install -m 644 %{SOURCE3} %{buildroot}/%{_datadir}/infinite/docs/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
install -m 644 assets/Infinite.ico  %{buildroot}/%{_datadir}/pixmaps/
install -m 644 assets/icon_1024.png %{buildroot}/%{_datadir}/pixmaps/Infinite.png

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
cat > %{buildroot}%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{name}
Exec=%{name}
Icon=Infinite
Comment=Infinite is a node-based audiovisual workstation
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
%doc README.md ARCHITECTURE.md press_kit/manuals/*.pdf docs/*
%license LICENSE
%{_bindir}/*
%{_libdir}/Infinite/*
%{_datadir}/applications/infinite.desktop
%{_datadir}/pixmaps/Infinite.ico
%{_datadir}/pixmaps/Infinite.png
%{_datadir}/infinite/icons/*.png
%{_datadir}/infinite/icons/*.ttf
%{_datadir}/infinite/fonts/*.ttf
%{_datadir}/infinite/fonts/*.otf
%{_datadir}/infinite/examples/*
%{_datadir}/infinite/models/*
%{_datadir}/infinite/docs/*
%{_datadir}/infinite/lang/*
%{_datadir}/infinite/templates/*
%{_datadir}/infinite/drumkits/*
%{_datadir}/infinite/plugin/*
%{_datadir}/infinite/starter-profile/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5.1-4
- update to 2.5.1-4

* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5.0-4
- update to 2.5.0-4

* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 2.4.0-4
- update to 2.4.0-4

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.3-4
- update to 2.3.3-4

* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.2-4
- update to 2.3.2-4

* Sun Dec 13 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.1-4
- update to 2.3.1-4

* Sat Dec 12 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.0-4
- update to 2.3.0-4

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.0-4
- update to 2.2.0-4

* Tue Nov 24 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-4
- update to 2.1.0-4

* Sun Nov 22 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-4
- update to 2.0.0-4

* Mon Nov 09 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-4
- update to 1.2.0-4

* Thu Nov 05 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-4
- update to 1.1.0-4

* Sun Nov 01 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-4
- update to 1.0.0-4

* Sat Oct 24 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.6-4
- update to 0.6.6-4

* Sat Oct 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-4
- update to 0.6.0-4

* Sun Oct 11 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-4
- update to 0.5.0-4 - fix packaging

* Sun Oct 11 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-3
- update to 0.5.0-3

* Wed Oct 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.7-3
- update to 0.4.7-3

* Thu Oct 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.6-3
- update to 0.4.6-3 - install pdf

* Thu Oct 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.6-2
- update to 0.4.6-2

* Sat Sep 26 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.5-2
- update to 0.4.5-2 - fix tinyfiledialog

* Sat Sep 26 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.5-1
- update to 0.4.5-1

* Fri Sep 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.3-1
- Initial spec
