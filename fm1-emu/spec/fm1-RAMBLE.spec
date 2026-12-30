# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAMBLE.webp

Name: fm1-RAMBLE
Version: 1.1.2
Release: 1%{?dist}
Summary: Offline text-to-speech for the FM-1. Write with word suggestions or the character grid. Preview eight voices, arrange phrases over drums and three synth or sample tracks, then record a line and play its syllables, freeze a vowel or stretch it into a pad.
License: MPL-2.0
URL: https://github.com/krachmaninoff/ramble-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ramble-1.1.2.fwsc

%description
Offline text-to-speech for the FM-1. Write with word suggestions or the character grid. Preview eight voices, arrange phrases over drums and three synth or sample tracks, then record a line and play its syllables, freeze a vowel or stretch it into a pad.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.2-1
- update to Wed Dec 30 2026-1