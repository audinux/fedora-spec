# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# fm1-PT_FM.webp

Name: fm1-PT_FM
Version: 0.26
Release: 1%{?dist}
Summary: A tracker: patterns up to 16 tracks wide play DX7 FM, Juno-106, TB-303 and chip synths, samples and FUSION (a chord, layer or kit on a key), 16 voices. A loop station, DJ decks, effects, punch-ins, automations, MIDI, USB audio. The copy here is old: the latest, 1.3, is on PT/FM's own page.
License: GPL-3.0
URL: https://github.com/hitosu/ptfm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ptfm-0.26+91deae9e.fwsc

%description
A tracker: patterns up to 16 tracks wide play DX7 FM, Juno-106, TB-303 and chip synths, samples and FUSION (a chord, layer or kit on a key), 16 voices. A loop station, DJ decks, effects, punch-ins, automations, MIDI, USB audio. The copy here is old: the latest, 1.3, is on PT/FM's own page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.26-1
- update to Sat Dec 19 2026-1