# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OM-2.webp

Name: fm1-OM-2
Version: 0.072
Release: 1%{?dist}
Summary: A groovebox for house, acid and trance with eight hand-drawn monsters that move with the music. Drums, bass, chords, leads, voices and 32 FM sounds, a pianoroll with probability, eight tracks and eight tapes.
License: MIT
URL: https://github.com/ascorbin/om-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/om2-0.072.fwsc

%description
A groovebox for house, acid and trance with eight hand-drawn monsters that move with the music. Drums, bass, chords, leads, voices and 32 FM sounds, a pianoroll with probability, eight tracks and eight tapes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.072-1
- update to Wed Dec 30 2026-1