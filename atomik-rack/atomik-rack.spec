# Status: active
# Tag: Editor, Audio, MIDI, Sequencer
# Type: Standalone
# Category: DAW, MIDI

%global debug_package %{nil}

Name: atomik-rack
Version: 0.5.0
Release: 1%{?dist}
Summary: A modular DAW written in Rust
License: GPL-3.0-or-later
URL: https://github.com/atomikfactory/atomik-rack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/atomikfactory/atomik-rack/archive/refs/tags/v%{version}-rc.1.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: fontconfig-devel
BuildRequires: python3
BuildRequires: desktop-file-utils

%description
A free, open-source, rack-based digital audio workstation written in Rust.
Put virtual devices in a rack, patch them together with audio, CV and note
cables, then sequence, record, mix and master the result with an arrangement,
a console and a master section.

%prep
%autosetup -n %{name}-%{version}-rc.1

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

cargo build --release --workspace

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik-mcp %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik-play %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik-plugin-host %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik-plugin-scan %{buildroot}/%{_bindir}/
install -m 755 target/release/atomik-render %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/examples/
cp -ra examples/* %{buildroot}/%{_datadir}/%{name}/examples/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/128x128/apps/
install -m 644 assets/icon/atomik-rack-128.png %{buildroot}/%{_datadir}/icons/hicolor/128x128/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/
install -m 644 assets/icon/atomik-rack-256.png %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/512x512/apps/
install -m 644 assets/icon/atomik-rack-512.png %{buildroot}/%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
install -m 644 assets/icon/atomik-rack.ico %{buildroot}/%{_datadir}/pixmaps/
install -m 644 assets/icon/atomik-rack.png %{buildroot}/%{_datadir}/pixmaps/

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 packaging/linux/io.github.atomikfactory.AtomikRack.desktop %{buildroot}/%{_datadir}/applications/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}/%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/io.github.atomikfactory.AtomikRack.desktop

install -m 755 -d %{buildroot}/%{_datadir}/metainfo/
install -m 644 packaging/linux/io.github.atomikfactory.AtomikRack.metainfo.xml.in %{buildroot}/%{_datadir}/metainfo/io.github.atomikfactory.AtomikRack.metainfo.xml

sed -i -e "s/@RELEASES@/%{version}/g" %{buildroot}/%{_datadir}/metainfo/io.github.atomikfactory.AtomikRack.metainfo.xml

install -m 755 -d %{buildroot}/%{_datadir}/mime/applications/
install -m 644 packaging/linux/io.github.atomikfactory.AtomikRack.mime.xml %{buildroot}/%{_datadir}/mime/applications/

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/io.github.atomikfactory.AtomikRack.desktop

%files
%doc README.md CHANGELOG.md CONTRIBUTING.md ROADMAP.md SECURITY.md SUPPORT.md docs/*
%license LICENSE
%{_bindir}/*
%{_datadir}/%{name}/examples*
%{_datadir}/pixmaps/*
%{_datadir}/icons/hicolor/128x128/apps/*
%{_datadir}/icons/hicolor/256x256/apps/*
%{_datadir}/icons/hicolor/512x512/apps/*
%{_datadir}/applications/io.github.atomikfactory.AtomikRack.desktop
%{_datadir}/metainfo/io.github.atomikfactory.AtomikRack.metainfo.xml
%{_datadir}/mime/applications/io.github.atomikfactory.AtomikRack.mime.xml

%changelog
* Mon Nov 23 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-1
- Initial spec file
