# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Rick_Wright.webp

Name: fm1-Rick_Wright
Version: 0.16
Release: 1%{?dist}
Summary: A tribute to Richard Wright: 48 sounds after his organs, pads, leads and strings, and ten drum kits, on four engines with per-sound effects. Four tracks, a phrase looper with overdub and play-over, and a prism on screen that answers the keys.
License: GPL-3.0
URL: https://github.com/rodrigoalbanovfx/rick-wright
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rickwright-0.16.fwsc

%description
A tribute to Richard Wright: 48 sounds after his organs, pads, leads and strings, and ten drum kits, on four engines with per-sound effects. Four tracks, a phrase looper with overdub and play-over, and a prism on screen that answers the keys.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.16-1
- update to Wed Dec 30 2026-1