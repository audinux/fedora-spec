# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Pocket_Band.webp

Name: fm1-Pocket_Band
Version: 0.4
Release: 1%{?dist}
Summary: A band in your FM-1. Pick a spot on a map of 16 genre towns and it writes a four-piece sketch: drums, bass, keys and lead in one key. Re-roll parts, audition players, jam, morph, play punch-in effects, edit steps, save four slots. With a rhythm game played over your own drum part.
License: GPL-3.0
URL: https://github.com/elpabl0/pocketband
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pocketband-0.4.fwsc

%description
A band in your FM-1. Pick a spot on a map of 16 genre towns and it writes a four-piece sketch: drums, bass, keys and lead in one key. Re-roll parts, audition players, jam, morph, play punch-in effects, edit steps, save four slots. With a rhythm game played over your own drum part.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4-1
- update to Wed Dec 30 2026-1