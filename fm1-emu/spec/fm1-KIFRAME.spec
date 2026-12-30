# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KIFRAME.png

Name: fm1-KIFRAME
Version: 2.2
Release: 1%{?dist}
Summary: A pocket groovebox with 16 sounds, six drum pieces and three note tracks: step sequencer with accents, ratchets and chance, eight chained patterns, arpeggiator, one-key chords, effects and eight songs to start from, Jingle Bells among them. Four styles (ambient, acid, techno, house) set the sounds…
License: MPL-2.0
URL: https://github.com/kiframe/kiframe-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kiframe-2.2.fwsc

%description
A pocket groovebox with 16 sounds, six drum pieces and three note tracks: step sequencer with accents, ratchets and chance, eight chained patterns, arpeggiator, one-key chords, effects and eight songs to start from, Jingle Bells among them. Four styles (ambient, acid, techno, house) set the sounds…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2-1
- update to Wed Dec 30 2026-1