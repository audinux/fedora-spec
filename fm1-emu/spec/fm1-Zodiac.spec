# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Zodiac.webp

Name: fm1-Zodiac
Version: 1.0.0
Release: 1%{?dist}
Summary: A playable toy for anyone, no music knowledge needed. Switch it on and it plays: twelve star signs, each a moving picture with its own gentle music. Press a button and the sign answers, turn a knob and the sound changes. Nothing to learn first, and you can leave it on for hours.
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-zodiac
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/zodiac-1.0.0.fwsc

%description
A playable toy for anyone, no music knowledge needed. Switch it on and it plays: twelve star signs, each a moving picture with its own gentle music. Press a button and the sign answers, turn a knob and the sound changes. Nothing to learn first, and you can leave it on for hours.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1