# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Rooster_BB-1.webp

Name: fm1-Rooster_BB-1
Version: 1.0
Release: 1%{?dist}
Summary: 1970s Turkish analog oriental rhythm box inspired by the Booster BRX-12. Dual analog drum synth and original BBX-12 samples with continuous blend, 27 multi-key layerable classic rhythms, live percussion face, 8-lane motion recording, saturation, delay, and reverb.
License: GPL-3.0
URL: https://github.com/basarunder/rooster-bb1-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/roosterbb1-1.0.fwsc

%description
1970s Turkish analog oriental rhythm box inspired by the Booster BRX-12. Dual analog drum synth and original BBX-12 samples with continuous blend, 27 multi-key layerable classic rhythms, live percussion face, 8-lane motion recording, saturation, delay, and reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1