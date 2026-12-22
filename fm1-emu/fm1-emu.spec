# Status: active
# Tag: Synthesizer
# Type: Plugin, Standalone, VST, VST3, CLAP
# Category: Audio, Synthesizer, Tool

%global debug_package %{nil}

Name: fm1-emu
Version: 0.6.1
Release: 2%{?dist}
Summary: Emulator for the M-VAVE FM-1 pocket synth: runs its firmwares unchanged in the browser and natively
License: MIT
URL: https://github.com/joakimeriksson/fm1-emu
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./fm1-emu-source.sh <TAG>
#        ./fm1-emu-source.sh v0.6.1

Source0: fm1-emu.tar.gz
Source1: fm1-emu-source.sh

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
BuildRequires: wayland-devel

Requires: license-%{name}

%description
The M-VAVE FM-1 is a pocket FM synthesizer, and a small community writes its own firmwares for it:
drum machines, grooveboxes, ambient generators, a chord harp. This project emulates the FM-1 itself,
its CPU, screen, keys, knobs and audio, so every one of those firmwares runs unchanged in a browser,
on a computer or as an instrument plugin in a DAW (AU, VST3). You can try a firmware before you
install it, write one without a synth on the desk, or just play.

%package -n license-%{name}
Summary: License and documentation for %{name}
License: MIT

%description -n license-%{name}
License and documentation for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: MIT
Requires: license-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: MIT
Requires: license-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n %{name}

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

cd crates/fm1-plugin
cargo build --release

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 target/release/fm1-emu %{buildroot}/%{_bindir}/
install -m 755 target/release/fm1-live %{buildroot}/%{_bindir}/

install -m 755 -d %{buildroot}%{_libdir}/vst3/fm1-plugin.vst3/Contents/%{_target}/
install -m 755 crates/fm1-plugin/target/release/libfm1_plugin.so %{buildroot}%{_libdir}/vst3/fm1-plugin.vst3/Contents/%{_target}/

install -m 755 -d %{buildroot}%{_libdir}/clap/
install -m 755 crates/fm1-plugin/target/release/libfm1_plugin.so %{buildroot}%{_libdir}/clap/fm1-plugin.clap

%files
%{_bindir}/*

%files -n license-%{name}
%doc README.md docs/*
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-2
- update to 0.6.1-2

* Fri Dec 11 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-2
- update to 0.6.0-2 - fix a typo

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-1
- update to 0.6.0-1

* Sun Dec 06 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.1-1
- Initial spec file
