# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-UMBRAL_-_Melodic_Techno_Groovebox.webp

Name: fm1-UMBRAL_-_Melodic_Techno_Groovebox
Version: 3.36
Release: 1%{?dist}
Summary: Press PLAY and let the music unfold. UMBRAL turns your FM-1 into a self-playing melodic techno groovebox: drums, bass, synth and pads, always in key. Shape it with TENSION and SPACE, play chords and melodies, hold REC to build and release for the drop. Four sonic worlds. One instrument. All live.
License: MPL-2.0
URL: https://github.com/albertoroda/umbral-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/umbralmelodictechnogroov-3.36.fwsc

%description
Press PLAY and let the music unfold. UMBRAL turns your FM-1 into a self-playing melodic techno groovebox: drums, bass, synth and pads, always in key. Shape it with TENSION and SPACE, play chords and melodies, hold REC to build and release for the drop. Four sonic worlds. One instrument. All live.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.36-1
- update to Wed Dec 30 2026-1