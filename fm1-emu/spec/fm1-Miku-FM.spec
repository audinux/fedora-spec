# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Miku-FM.webp

Name: fm1-Miku-FM
Version: 0.9
Release: 1%{?dist}
Summary: A singing songwriter: a pixel singer sings your songs in Japanese and English, consonants and all, over FM chords, bass and drums. Type words on the keys or in the web editor, play them a syllable per note, shape her voice and watch her dance. 10 song slots.
License: GPL-3.0
URL: https://github.com/MichaelAPerry/MIKU-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://github.com/MichaelAPerry/MIKU-FM1/releases/download/v0.9/miku-fm-0.9.fwsc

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
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Thu Dec 17 2026-1