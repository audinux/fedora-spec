# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DuBStatioN.webp

Name: fm1-DuBStatioN
Version: 1.3.0
Release: 1%{?dist}
Summary: DuBStatioN: two MP3 decks the black keys drive, automixing in tempo, a four-band ISO filter with kill switches, a computer's audio over USB with its own tone on HOME, a dub siren whose tape echo answers it, and two send keys - the echo or the reverb takes what plays while its key is held.
License: MPL-2.0
URL: https://github.com/altessproduction/DuB-StatioN-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dubstation-1.3.0.fwsc

%description
DuBStatioN: two MP3 decks the black keys drive, automixing in tempo, a four-band ISO filter with kill switches, a computer's audio over USB with its own tone on HOME, a dub siren whose tape echo answers it, and two send keys - the echo or the reverb takes what plays while its key is held.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to Wed Dec 30 2026-1