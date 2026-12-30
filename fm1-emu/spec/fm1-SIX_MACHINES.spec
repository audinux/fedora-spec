# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SIX_MACHINES.webp

Name: fm1-SIX_MACHINES
Version: 0.2.0
Release: 1%{?dist}
Summary: A performance drum machine in the spirit of the Elektron boxes and the LXR-02: six machines with an FM drum and cymbals, four sweetspot macros each, p-locks, conditions, retrigs, a master with compressor, reverb and delay, live pads and mutes; follows MIDI clock in or leads with clock out.
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/SIX_MACHINES
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sixmachines-0.2.0.fwsc

%description
A performance drum machine in the spirit of the Elektron boxes and the LXR-02: six machines with an FM drum and cymbals, four sweetspot macros each, p-locks, conditions, retrigs, a master with compressor, reverb and delay, live pads and mutes; follows MIDI clock in or leads with clock out.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Wed Dec 30 2026-1