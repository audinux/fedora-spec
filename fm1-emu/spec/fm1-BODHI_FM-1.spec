# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BODHI_FM-1.webp

Name: fm1-BODHI_FM-1
Version: 0.5.1
Release: 1%{?dist}
Summary: A chanting monk over a drone of monks and a monastery's ritual percussion (nga drum, silnyen cymbals, drilbu bell): MonkSynth's formant singer with scale lock (ragas, Japanese and pentatonic scales), pressure opening the vowel and a starfield that follows the sound.
License: GPL-3.0
URL: https://github.com/aastaneh/bodhi
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bodhifm1-0.5.1.fwsc

%description
A chanting monk over a drone of monks and a monastery's ritual percussion (nga drum, silnyen cymbals, drilbu bell): MonkSynth's formant singer with scale lock (ragas, Japanese and pentatonic scales), pressure opening the vowel and a starfield that follows the sound.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.1-1
- update to Wed Dec 30 2026-1