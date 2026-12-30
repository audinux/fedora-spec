# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KOI.webp

Name: fm1-KOI
Version: 0.1
Release: 1%{?dist}
Summary: Sing into a koi pond and it sings back. Eight koi change your voice, from twin echoes to a cello or a whistling loon, and the pond answers with chords. Keys, arpeggiator, a sound looper and a note looper join in. Needs a microphone on a USB sound card with its own power.
License: GPL-3.0
URL: https://github.com/ephemeralwaves/koi-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/koi-0.1.fwsc

%description
Sing into a koi pond and it sings back. Eight koi change your voice, from twin echoes to a cello or a whistling loon, and the pond answers with chords. Keys, arpeggiator, a sound looper and a note looper join in. Needs a microphone on a USB sound card with its own power.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1