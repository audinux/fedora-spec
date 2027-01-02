# Status: active
# Tag: Tool, Video, Audio
# Type: Standalone
# Category: Tool

%global debug_package %{nil}

Name: lactea
Version: 0.4.0
Release: 1%{?dist}
Summary: Pure-Rust MilkDrop 2/3 and projectM-compatible music visualizer on wgpu: embeddable engine, standalone app, C API
License: Apache-2.0 AND MIT
URL: https://github.com/M0Rf30/lactea
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/M0Rf30/lactea/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: python3
BuildRequires: git
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: pipewire-devel
BuildRequires: clang-devel
BuildRequires: desktop-file-utils

%description
Lactea renders MilkDrop 2, MilkDrop 3 and projectM presets on wgpu (Vulkan, Metal, DX12, GL, WebGPU).
It ships as a library (lactea) that renders into any wgpu texture you provide, a C library (lactea-capi)
for non-Rust hosts, a standalone app (lactea-app, binary lactea), a Kodi addon and a web demo (WebGPU required).
The library opens no windows or audio devices and never touches the filesystem, so it also builds for the web.

%package devel
Summary: Development files for %{name}

%description devel
The %{name}-devel package contains header files for %{name}.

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

export RUST_BACKTRACE=1

cargo build --workspace --release

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 target/release/lactea %{buildroot}/%{_bindir}/
install -m 755 target/release/lactea-preset-check %{buildroot}/%{_bindir}/
install -m 755 target/release/fdcompare %{buildroot}/%{_bindir}/
install -m 755 target/release/fdrender %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/presets/
cp -ra examples/web/presets/* %{buildroot}/%{_datadir}/%{name}/presets/

install -m 755 -d %{buildroot}/%{_datadir}/%{name}/examples/capi/
cp -ra crates/lactea-capi/examples/c/* %{buildroot}/%{_datadir}/%{name}/examples/capi/

install -m 755 -d %{buildroot}/%{_includedir}/
install -m 644 crates/lactea-capi/include/lactea.h %{buildroot}/%{_includedir}/

install -m 755 -d %{buildroot}/%{_libdir}/
install -m 755 target/release/liblactea_capi.so %{buildroot}/%{_libdir}/

# Install docs
install -m 755 -d %{buildroot}/%{_datadir}/%{name}/docs/
cp -ra docs/* %{buildroot}/%{_datadir}/%{name}/docs/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
install -m 644 packaging/lactea.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 644 packaging/lactea.desktop %{buildroot}/%{_datadir}/applications/

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}/%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/%{name}.desktop

%files
%doc README.md CHANGELOG.md
%license LICENSE-APACHE LICENSE-MIT
%{_bindir}/*
%dir %{_datadir}/%{name}/presets
%{_datadir}/%{name}/presets/*
%dir %{_datadir}/%{name}/docs
%{_datadir}/%{name}/docs/*
%{_datadir}/icons/hicolor/scalable/apps/*
%{_datadir}/applications/*

%files devel
%{_includedir}/*
%{_libdir}/*
%dir %{_datadir}/%{name}/examples
%dir %{_datadir}/%{name}/examples/capi
%{_datadir}/%{name}/examples/capi/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.4.0-1
- Initial spec file
