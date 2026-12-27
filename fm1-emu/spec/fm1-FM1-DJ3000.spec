# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-FM1-DJ3000.webp

Name: fm1-FM1-DJ3000
Version: 1.3
Release: 1%{?dist}
Summary: One DJ deck per FM-1 for rekordbox MP3s from a Mac: hot cues, loops, key lock. Up to six share one beat over WiFi (two tested). USB stick playback is not tested on a real unit. Made from DJ-FM 1500 by Francisco Outón. Presented by Element 83, a Bass Music Producer/DJ from the Pacific Northwest USA.
License: MPL-2.0
URL: https://github.com/Element83-music/fm1-dj3000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1dj3000-1.3.fwsc

%description
One DJ deck per FM-1 for rekordbox MP3s from a Mac: hot cues, loops, key lock. Up to six share one beat over WiFi (two tested). USB stick playback is not tested on a real unit. Made from DJ-FM 1500 by Francisco Outón. Presented by Element 83, a Bass Music Producer/DJ from the Pacific Northwest USA.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Sun Dec 27 2026-1