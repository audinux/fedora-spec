# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Soft_Wax.webp

Name: fm1-Soft_Wax
Version: 2.1
Release: 1%{?dist}
Summary: Dub chords and a four-line delay. One chord voice made for the offbeat stab, and four echo lines that feed into one another, with reverb, chorus and tape. Drums, a bass and a pad play along, a loop holds what you play, and MIDI out drives your drum machines and synths.
License: GPL-3.0
URL: https://github.com/Rastapopolix/soft-wax
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/softwax-2.1.fwsc

%description
Dub chords and a four-line delay. One chord voice made for the offbeat stab, and four echo lines that feed into one another, with reverb, chorus and tape. Drums, a bass and a pad play along, a loop holds what you play, and MIDI out drives your drum machines and synths.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 2.1-1
- update to Fri Jan 01 2027-1