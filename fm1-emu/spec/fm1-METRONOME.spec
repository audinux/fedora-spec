# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-METRONOME.webp

Name: fm1-METRONOME
Version: 0.4
Release: 1%{?dist}
Summary: A stage metronome: 16 songs on the white keys, each with its own tempo, meter, pattern and sound, switched at the next bar. Tempo markings, meter presets up to 7/8, tap tempo. Web pages plan the setlist and play along over USB or Bluetooth: a conductor beating the meter, clicks from the computer.
License: GPL-3.0
URL: https://github.com/daviddwlee84/fm1-metronome
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/metronome-0.4.fwsc

%description
A stage metronome: 16 songs on the white keys, each with its own tempo, meter, pattern and sound, switched at the next bar. Tempo markings, meter presets up to 7/8, tap tempo. Web pages plan the setlist and play along over USB or Bluetooth: a conductor beating the meter, clicks from the computer.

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