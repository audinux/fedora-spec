# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-CORD.webp

Name: fm1-CORD
Version: 1.0.3
Release: 1%{?dist}
Summary: Pick a chord progression, press Play, and play along with drums, bass and chords. Adjust the progression, sounds and groove to build backing tracks for practicing, jamming and writing songs.
License: GPL-3.0
URL: https://github.com/chasedeanda/cord-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/cord-1.0.3.fwsc

%description
Pick a chord progression, press Play, and play along with drums, bass and chords. Adjust the progression, sounds and groove to build backing tracks for practicing, jamming and writing songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Thu Dec 17 2026-1