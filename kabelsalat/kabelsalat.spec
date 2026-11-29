# Status: active
# Tag: Jack, Modular
# Type: Standalone
# Category: Audio, Tool

%global debug_package %{nil}

Name: kabelsalat
Version: 0.4.0
Release: 1%{?dist}
Summary: Live audio/MIDI wiring, alive — an AUM-style plugin host for Linux with animated cables
License: MIT
URL: https://github.com/ssalentin/kabelsalat
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/ssalentin/kabelsalat/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: libxkbcommon-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libglvnd-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: dbus-devel
BuildRequires: lilv-devel
BuildRequires: wayland-devel
BuildRequires: python3
BuildRequires: desktop-file-utils

%description
kabelsalat is a host for playing live. Synths and effects sit in a rack,
connected by patch cables you can see and grab, and everything you play
goes straight to the speakers. Several setups ("rigs") sound at once,
each from its own keyboard, and a setlist switches between songs without a gap.
It is for keyboard players, organists, guitarists and anyone who wants a stage
rig on a Linux laptop or a Raspberry Pi. It hosts any CLAP, VST3 or LV2 plugin.

%prep
%autosetup -n %{name}-%{version}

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
install -m 755 target/release/kabelsalat %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/instruments/
cp -ra instruments/* %{buildroot}/%{_datadir}/%{name}/instruments/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
cp assets/logo.png %{buildroot}/%{_datadir}/pixmaps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
cp assets/logo.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg


# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 packaging/kabelsalat.desktop %{buildroot}/%{_datadir}/applications/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%doc README.md CHANGELOG.md docs/*
%license LICENSE
%{_bindir}/*
%{_datadir}/pixmaps/*
%{_datadir}/icons/hicolor/scalable/apps/*
%{_datadir}/applications/*
%{_datadir}/%{name}/instruments/*

%changelog
* Sun Nov 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.0-1
- update to 0.4.0-1

* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1
- Initial spec file
