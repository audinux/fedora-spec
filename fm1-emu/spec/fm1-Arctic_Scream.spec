# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Arctic_Scream.webp

Name: fm1-Arctic_Scream
Version: 2.2.1
Release: 1%{?dist}
Summary: Now supports Wi-Fi! Play straight to Ableton Note on your phone, with Ableton Link and Bluetooth MIDI too. Long dark screaming ambient from the frozen Arctic. A living feedback loop creeps out of the cold and grows into a howl, ice sings when struck, wind drifts over the tundra. Four tracks, ten…
License: GPL-3.0
URL: https://github.com/PolarPatch/Arctic-scream-FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/arctic-2.2.1.fwsc

%description
Now supports Wi-Fi! Play straight to Ableton Note on your phone, with Ableton Link and Bluetooth MIDI too. Long dark screaming ambient from the frozen Arctic. A living feedback loop creeps out of the cold and grows into a howl, ice sings when struck, wind drifts over the tundra. Four tracks, ten…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.1-1
- update to Wed Dec 30 2026-1