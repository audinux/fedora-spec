# Status: active
# Tag: Tool
# Type: Standalone
# Category: Tool

%global debug_package %{nil}

Name: m-flasher
Version: 0.13.0
Release: 1%{?dist}
Summary: Back up, restore and reinstall the firmware of an M-VAVE FM-1
License: GPL-3.0-or-later
URL: https://github.com/jvitkauskas/m-flasher
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/jvitkauskas/m-flasher/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: python3
BuildRequires: systemd-rpm-macros
BuildRequires: desktop-file-utils

%description
Back up, restore and reinstall the firmware of an M-VAVE FM-1 (or its rebranded twin, the Fame MiniFM)
or SMK-37 Pro / Elite over USB, and install m-bootloader. It talks to the chip's built-in USB download
mode, so it also works when the firmware on the unit is broken.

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
install -m 755 target/release/m-flasher %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_udevrulesdir}/
install -m 644 linux/70-m-flasher.rules %{buildroot}/%{_udevrulesdir}/

install -m 755 -d %{buildroot}/%{_modulesloaddir}/
install -m 644 linux/package/modules-load.conf %{buildroot}/%{_modulesloaddir}/m-flasher.conf

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
cp assets/icon-256.png %{buildroot}/%{_datadir}/pixmaps/io.github.jvitkauskas.m-flasher.png

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 linux/package/io.github.jvitkauskas.m-flasher.desktop %{buildroot}/%{_datadir}/applications/

install -m 755 -d %{buildroot}/%{_metainfodir}/
install -m 644 linux/package/io.github.jvitkauskas.m-flasher.metainfo.xml %{buildroot}/%{_metainfodir}/

install -m 755 -d %{buildroot}/%{_mandir}/man1/
install -m 644 linux/package/m-flasher.1 %{buildroot}/%{_mandir}/man1/

install -m 755 -d %{buildroot}/%{_libexecdir}/m-flasher/
install -m755 linux/package/postinstall.sh %{buildroot}/%{_libexecdir}/m-flasher/
install -m755 linux/package/postremove.sh  %{buildroot}/%{_libexecdir}/m-flasher/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/*.desktop

%posttrans
%{_libexecdir}/m-flasher/postinstall.sh || :

%postun
%{_libexecdir}/m-flasher/postremove.sh || :

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files
%doc README.md docs/*
%license LICENSE
%{_bindir}/*
%{_datadir}/pixmaps/*
%{_datadir}/applications/*
%{_udevrulesdir}/*
%{_modulesloaddir}/*
%{_metainfodir}/*
%{_mandir}/man1/*
%{_libexecdir}/m-flasher/*

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.13.0-1
- update to 0.13.0-1

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.12.1-1
- Initial spec file
