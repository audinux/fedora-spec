# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Pelagos.webp

Name: fm1-Pelagos
Version: 2.2
Release: 1%{?dist}
Summary: Big, slow synthesizer music with pictures you play. Lean on the keys: brass opens and a choir joins. Record a tune and it follows your chords. Choose one of 24 scales: its keys light up, one finger plays its chords, and ready-made progressions follow it. Left alone, a film plays on.
License: GPL-3.0
URL: https://github.com/toonvank/fm1-pelagos
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pelagos-2.2.fwsc

%description
Big, slow synthesizer music with pictures you play. Lean on the keys: brass opens and a choir joins. Record a tune and it follows your chords. Choose one of 24 scales: its keys light up, one finger plays its chords, and ready-made progressions follow it. Left alone, a film plays on.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 2.2-1
- update to Fri Jan 01 2027-1