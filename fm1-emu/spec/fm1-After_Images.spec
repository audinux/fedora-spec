# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-After_Images.webp

Name: fm1-After_Images
Version: 3.11
Release: 1%{?dist}
Summary: Turns the FM-1 into an endless ambient machine. Press REC and it composes a new piece in key: four layers, eleven generative sequencers and twenty-five sound engines, with shimmer, echo and tape, three visuals, MIDI clock and USB audio. Play along on the keys.
License: MPL-2.0
URL: https://github.com/TheGrizard/After-Images
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/afterimages-3.11.fwsc

%description
Turns the FM-1 into an endless ambient machine. Press REC and it composes a new piece in key: four layers, eleven generative sequencers and twenty-five sound engines, with shimmer, echo and tape, three visuals, MIDI clock and USB audio. Play along on the keys.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.11-1
- update to Wed Dec 30 2026-1