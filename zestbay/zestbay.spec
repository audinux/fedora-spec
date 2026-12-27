# Status: active
# Tag: Session, OSC, Jack
# Type: Standalone
# Category: Session Mngmt
# Screenshot: zestbay.png

%global debug_package %{nil}

Name: zestbay
Version: 1.7.1
Release: 1%{?dist}
Summary: A PipeWire patchbay for Linux that visualizes your audio graph, hosts LV2 effects plugins inline, and auto-connects ports with persistent routing rules.
License: MIT
URL: https://github.com/lemonxah/zestbay
ExclusiveArch: x86_64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/lemonxah/zestbay/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: cmake
BuildRequires: clang
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: lilv-devel
BuildRequires: lv2-devel
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: pipewire-devel
BuildRequires: dbus-devel
BuildRequires: suil-devel
BuildRequires: gtk3-devel
BuildRequires: python3
BuildRequires: desktop-file-utils

Requires: dbus
Requires: suil

%description
ZestBay is a visual audio routing tool for PipeWire on Linux.
It lets you see every audio node in your system (applications, hardware devices, virtual sinks),
connect and disconnect ports with drag-and-drop, host LV2, VST3, and CLAP effects plugins inline,
and define patchbay rules that automatically restore your routing whenever devices or apps appear.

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

cargo build --workspace --release

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 -d %{buildroot}/%{_libdir}/%{name}/
install -m 755 -d %{buildroot}/%{_datadir}/applications/
install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/

install -m 755 target/release/zestbay %{buildroot}/%{_bindir}/

install -m 644 zestbay.desktop %{buildroot}/%{_datadir}/applications/zestbay.desktop
install -m 644 images/zesticon.png %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/zestbay.png
install -m 644 images/zesttray.png %{buildroot}/%{_datadir}/icons/hicolor/256x256/apps/zestbay-tray.png

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}
%{_datadir}/applications/zestbay.desktop
%{_datadir}/icons/hicolor/256x256/apps/zestbay.png
%{_datadir}/icons/hicolor/256x256/apps/zestbay-tray.png

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.1-1
- update to 1.7.1-1

* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.5-1
- update to 1.6.5-1

* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.4-1
- update to 1.6.4-1

* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.1-1
- update to 1.6.1-1

* Wed Dec 16 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.3-1
- update to 1.5.3-1

* Sat Dec 12 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.2-1
- update to 1.5.2-1

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.1-1
- update to 1.5.1-1

* Tue Dec 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.3-1
- update to 1.4.3-1

* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.2-1
- update to 1.3.2-1

* Mon Nov 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.13-1
- update to 1.2.13-1

* Wed Nov 25 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.12-1
- update to 1.2.12-1

* Sun Nov 22 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.11-1
- update to 1.2.11-1

* Mon Nov 16 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.8-1
- update to 1.2.8-1

* Fri Nov 13 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.7-1
- update to 1.2.7-1

* Thu Nov 12 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.6-1
- update to 1.2.6-1

* Wed Nov 11 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.5-1
- update to 1.2.5-1

* Tue Nov 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.4-1
- update to 1.2.4-1

* Tue Nov 10 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.3-1
- update to 1.2.3-1

* Mon Nov 09 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.2-1
- update to 1.2.2-1

* Sun Nov 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to 1.2.1-1

* Thu Oct 29 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.2-1
- update to 1.1.2-1

* Thu Oct 29 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to 1.1.1-1

* Thu Oct 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.8-1
- update to 0.8.8-1

* Mon Aug 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.6-1
- Initial spec file
