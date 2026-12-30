# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Miku-FM.webp

Name: fm1-Miku-FM
Version: 1.0
Release: 1%{?dist}
Summary: A singing songwriter: a pixel singer sings your songs in Japanese and English, consonants and all, over FM chords, bass and drums. Type words on the keys or in the web editor, play them a syllable per note, shape her voice and watch her dance. 10 song slots.
License: GPL-3.0
URL: https://github.com/MichaelAPerry/MIKU-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://github.com/MichaelAPerry/MIKU-FM1/releases/download/v1.0/miku-fm-1.0.fwsc

%description
A singing songwriter: a pixel singer sings your songs in Japanese and English, consonants and all, over FM chords, bass and drums. Type words on the keys or in the web editor, play them a syllable per note, shape her voice and watch her dance. 10 song slots.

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