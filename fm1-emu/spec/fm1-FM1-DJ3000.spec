# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1-DJ3000.webp

Name: fm1-FM1-DJ3000
Version: 2.0
Release: 1.beta%{?dist}
Summary: Two pieces of gear, one firmware: choose DJ DECK or JAM FADER at power-on. Play rekordbox MP3s with hot cues, loops and key lock, in sync with other FM-1s over WiFi, or crossfade their decks from the keys. Presented by Element 83, Pacific Northwest USA. From DJ-FM 1500 by Francisco Outón.
License: MPL-2.0
URL: https://github.com/Element83-music/fm1-dj3000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1dj3000-2.0-beta.fwsc

%description
Two pieces of gear, one firmware: choose DJ DECK or JAM FADER at power-on. Play rekordbox MP3s with hot cues, loops and key lock, in sync with other FM-1s over WiFi, or crossfade their decks from the keys. Presented by Element 83, Pacific Northwest USA. From DJ-FM 1500 by Francisco Outón.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0-1.beta
- update to Thu Dec 31 2026-1