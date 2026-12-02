# Status: active
# Tag: Tool, Video, Audio
# Type: Standalone
# Category: Tool
# Screenshot: hydra.png

%global debug_package %{nil}

%global commit0 0a2cd10269f3d7b19095e261588df0f41139ab61

Name: hydra-rust
Version: 0.0.1
Release: 29%{?dist}
Summary: Prototype of hydra remade in Rust
License: AGPL-3.0-or-later
URL: https://github.com/sova-org/hydra-rust
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/ycollet/hydra-rust/archive/%{commit0}.tar.gz#/hydra-rust.tar.gz
Source1: hydra-examples.tar.gz
Source2: http://ycollette.free.fr/Guitare/hydra-sketches.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: git
BuildRequires: rustup
BuildRequires: clang-devel
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: libv4l-devel
BuildRequires: wayland-devel
BuildRequires: python3
BuildRequires: desktop-file-utils

Requires: (ffmpeg or ffmpeg-free)
Requires: license-%{name}

%description
A Rust port of Hydra — the live-codable video synthesizer created by Olivia Jack. Takes Rhai scripts,
compiles them to GLSL shaders, and renders them via OpenGL. The core is a library with zero GUI
dependencies, suitable for embedding. A standalone binary is included for testing and standalone use.
Originally extracted from Sova, the polyglot live coding sequencer.
Some shortcuts:
- Ctrl/Cmd + Enter         Evaluate the current sketch
- Ctrl/Cmd + S             Save the current sketch to a .hydra file
- Ctrl/Cmd + O             Open a .hydra file
- Ctrl/Cmd + Shift + H     Toggle editor visibility (hide the code overlay, keep the visuals running)
- Tab                      Toggle the options sidebar — tempo/font/text-opacity, camera status, and the scene-bank grid (see below)
- Alt + 0-9 / A-F          Recall slot 0-F (hex) in the active bank — loads and immediately evaluates its saved code
- Alt + Shift + 0-9 / A-F  Save the editor's current code into that slot
- Alt + -> / <-            Cycle to the previous/next scene bank
- Alt + X                  Export the active bank (16 slots) as a .bhr file
- Alt + I                  Import a .bhr file into the active bank, replacing its 16 slots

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

%prep
%autosetup -n %{name}-%{commit0}

%build

%set_build_flags

export RUSTFLAGS="-g -O"

export CWD=`pwd`
export RUSTUP_HOME="$CWD/rustup"
export CARGO_HOME="$CWD/cargo"
# rustup-init -y --no-modify-path --default-toolchain=1.76.0-x86_64-unknown-linux-gnu
# rustup-init -y --no-modify-path --default-toolchain=nightly-x86_64-unknown-linux-gnu
# source cargo/env
# rustup target list
# cargo build --release

%ifarch x86_64
rustup-init -y --no-modify-path --default-toolchain nightly-x86_64-unknown-linux-gnu
%endif
%ifarch aarch64
rustup-init -y --no-modify-path --default-toolchain nightly-aarch64-unknown-linux-gnu
%endif
source cargo/env

cargo build --release --features all

cargo xtask bundle hydra-plugin --release

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 target/release/hydra %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
cp -ra target/bundled/Hydra.vst3 %{buildroot}/%{_libdir}/vst3/

install -m 755 -d %{buildroot}/%{_libdir}/clap/
cp -ra target/bundled/Hydra.clap %{buildroot}/%{_libdir}/clap/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/
pushd %{buildroot}/%{_datadir}/%{name}/
tar xvfz %{SOURCE1}
tar xvfz %{SOURCE2}
popd

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/examples/
cp -ra examples/* %{buildroot}/%{_datadir}/%{name}/examples/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
cp assets/hydra.png %{buildroot}/%{_datadir}/pixmaps/
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
cp assets/hydra.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/

cat > %{buildroot}%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{name}
Exec=hydra
Icon=hydra
Comment=Prototype of hydra remade in Rust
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

%files -n license-%{name}
%doc README.md CHANGELOG.md SPEC.md DOCUMENTATION.md
%license LICENSE

%files
%{_bindir}/*
%{_datadir}/%{name}/hydra-examples/*
%{_datadir}/%{name}/hydra-sketches/*
%{_datadir}/%{name}/examples/*
%{_datadir}/icons/hicolor/scalable/apps/*
%{_datadir}/pixmaps/*
%{_datadir}/applications/*

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-29
- update to 0.0.1-29 - update to last master

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-28
- update to 0.0.1-28 - update to last master

* Fri Nov 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-27
- update to 0.0.1-27 - update to last master

* Thu Nov 26 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-26
- update to 0.0.1-26 - update to last master

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-25
- update to 0.0.1-25 - update to last master

* Thu Nov 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-24
- update to 0.0.1-24 - update to last master

* Tue Nov 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-23
- update to 0.0.1-23 - update to last master

* Tue Nov 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-22
- update to 0.0.1-22 - update to last master

* Wed Oct 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-21
- update to 0.0.1-21 - update to last master

* Tue Oct 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-20
- update to 0.0.1-20 - update to last master

* Tue Oct 13 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-19
- update to 0.0.1-19 - update to last master

* Mon Oct 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-18
- update to 0.0.1-18 - add vst3 and clap plugins

* Mon Oct 12 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-17
- update to 0.0.1-17

* Fri Oct 09 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-16
- update to 0.0.1-16 - update shortcuts

* Thu Oct 08 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-15
- update to 0.0.1-15 - some new shortcuts + setFunction

* Thu Oct 08 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-14
- update to 0.0.1-14 - fixes + some new shortcuts

* Wed Sep 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-13
- update to 0.0.1-13 - update to last master - add osc

* Mon Sep 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-12
- update to 0.0.1-12 - update to last master - fix console bugs

* Sat Sep 26 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-11
- update to 0.0.1-11 - update to last master

* Fri Sep 25 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-10
- update to 0.0.1-10 - update to last master

* Thu Sep 24 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-9
- update to 0.0.1-9 - update to last master - add webrtc functions

* Wed Sep 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-8
- update to 0.0.1-8 - update to last master - add documentation

* Tue Sep 15 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-7
- update to 0.0.1-7 - update to last master - add video + fixes

* Mon Sep 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-6
- update to 0.0.1-6 - update to last master - add midi + image_url

* Sun Sep 13 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-5
- update to 0.0.1-5 - update to last master

* Thu Sep 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-4
- update to 0.0.1-4 - activate audio - use fork

* Mon Sep 07 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-3
- update to 0.0.1-3 - activate webcam

* Sun Sep 06 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-2
- update to 0.0.1-2 - add examples

* Mon Jul 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial spec file
