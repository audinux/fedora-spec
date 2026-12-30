# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DRIFTLAND.webp

Name: fm1-DRIFTLAND
Version: 0.2
Release: 1%{?dist}
Summary: A cozy lo-fi landscape. Drift through eight pixel places, each with its own key, tempo and little band. The left keys play whole chords, the right keys a melody that always stays in key. PLAY starts a dusty beat, DRIFT lets it play by itself, and the world moves with the music.
License: GPL-3.0
URL: https://github.com/PonkFM/driftland
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/driftland-0.2.fwsc

%description
A cozy lo-fi landscape. Drift through eight pixel places, each with its own key, tempo and little band. The left keys play whole chords, the right keys a melody that always stays in key. PLAY starts a dusty beat, DRIFT lets it play by itself, and the world moves with the music.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1