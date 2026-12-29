# Status: active
# Tag: Jack, Alsa
# Type: Language
# Category: Audio, Synthesizer, Programming

%global debug_package %{nil}

%global commit0 f33601b9e6b58b39b2a58caa1c68574af3920318

Name: ribber
Version: 0.2.0
Release: 6%{?dist}
Summary: A standalone Rust version of the Gibber live code environment
License: MIT
URL: https://github.com/ycollet/ribber
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/ycollet/ribber/archive/%{commit0}.tar.gz#/ribber.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: git
BuildRequires: rustup
BuildRequires: python3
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
BuildRequires: pipewire-devel
BuildRequires: desktop-file-utils

%description
A standalone native Rust audiovisual live-coding application, with an embedded JavaScript editor and a
deliberately limited Gibber-style API. No browser, Node.js, Web Audio, WebGL, or upstream JavaScript
libraries are required at runtime.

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

cargo build --release

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 target/release/ribber %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/examples/
cp -ra examples/* %{buildroot}/%{_datadir}/%{name}/examples/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
cp assets/ribber.png %{buildroot}/%{_datadir}/pixmaps/
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
cp assets/ribber.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 packaging/%{name}.desktop %{buildroot}/%{_datadir}/applications/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%doc README.md
%license LICENSE
%{_bindir}/*
%{_datadir}/%{name}/examples/*
%{_datadir}/icons/hicolor/scalable/apps/*
%{_datadir}/pixmaps/*
%{_datadir}/applications/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-6
- update to 0.2.0-6

* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-5
- update to 0.2.0-5

* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-4
- update to 0.2.0-4

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-3
- update to 0.2.0-3

* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-2
- update to 0.2.0-2

* Fri Dec 18 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- Initial spec file
