# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Lovemore.webp

Name: fm1-Lovemore
Version: 0.3
Release: 1%{?dist}
Summary: A warm shoegaze chord instrument. Hold a chord and sink into it: soft layers swell in, sway and roll over you in slow waves. Freeze the reverb, drift through your chords, or wash up a new random sound. Every knob moves a little vaporwave world on the screen.
License: GPL-3.0
URL: https://github.com/yonners/lovemore
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lovemore-0.3.fwsc

%description
A warm shoegaze chord instrument. Hold a chord and sink into it: soft layers swell in, sway and roll over you in slow waves. Freeze the reverb, drift through your chords, or wash up a new random sound. Every knob moves a little vaporwave world on the screen.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Wed Dec 30 2026-1