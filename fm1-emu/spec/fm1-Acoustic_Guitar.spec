# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Acoustic_Guitar.webp

Name: fm1-Acoustic_Guitar
Version: 1.0
Release: 1%{?dist}
Summary: An acoustic guitar and practice partner. Strum real chord shapes with one key, or pick the strings. Find a key's chords on a circle, see scales on a guitar neck, and loop chord lists with drums while you solo on your own guitar. Modelled in code, no samples.
License: MPL-2.0
URL: https://github.com/saeen007/Acoustic-Guitar
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/acousticguitar-1.0.fwsc

%description
An acoustic guitar and practice partner. Strum real chord shapes with one key, or pick the strings. Find a key's chords on a circle, see scales on a guitar neck, and loop chord lists with drums while you solo on your own guitar. Modelled in code, no samples.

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