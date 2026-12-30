# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Walzwerk.webp

Name: fm1-Walzwerk
Version: 1.0
Release: 1%{?dist}
Summary: A techno groovebox with eleven tracks: drums, bass, a hypnotic line, chords and air, on a step sequencer in six styles. Write the parts and shape their sound yourself, or let it play by itself: it keeps the music moving and blends songs into a whole DJ set. Step in at any moment.
License: GPL-3.0
URL: https://github.com/hacha/walzwerk
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/walzwerk-1.0.fwsc

%description
A techno groovebox with eleven tracks: drums, bass, a hypnotic line, chords and air, on a step sequencer in six styles. Write the parts and shape their sound yourself, or let it play by itself: it keeps the music moving and blends songs into a whole DJ set. Step in at any moment.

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