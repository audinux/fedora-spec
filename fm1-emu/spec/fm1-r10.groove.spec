# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-r10.groove.webp

Name: fm1-r10.groove
Version: 0.5.0
Release: 1%{?dist}
Summary: A hip-hop groovebox: 12 tracks and 64 patterns with p-locks, swing, ratchets, chords and arps; drum kits, bass, keys, piano, strings, brass, choir, synths and more; inserts, sends and 32 punch-in FX; stems and MIDI export.
License: GPL-3.0
URL: https://github.com/r10makesbeats/r10.groove
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/r10groove-0.5.0.fwsc

%description
A hip-hop groovebox: 12 tracks and 64 patterns with p-locks, swing, ratchets, chords and arps; drum kits, bass, keys, piano, strings, brass, choir, synths and more; inserts, sends and 32 punch-in FX; stems and MIDI export.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-1
- update to Thu Dec 17 2026-1