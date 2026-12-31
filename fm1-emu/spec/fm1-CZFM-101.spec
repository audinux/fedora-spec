# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-CZFM-101.webp

Name: fm1-CZFM-101
Version: 1.1.0
Release: 1%{?dist}
Summary: CZFM-101: Casio CZ-101 style phase distortion synthesizer firmware for the M-VAVE FM-1.
License: MIT
URL: https://github.com/DanielB2810/FM1-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/czfm101-1.1.0.fwsc

%description
CZFM-101: Casio CZ-101 style phase distortion synthesizer firmware for the M-VAVE FM-1.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Thu Dec 31 2026-1