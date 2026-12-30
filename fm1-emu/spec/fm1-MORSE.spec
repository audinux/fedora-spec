# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MORSE.webp

Name: fm1-MORSE
Version: 0.8
Release: 1%{?dist}
Summary: Learn and use Morse code: key on the piano keys (straight key or iambic paddles) and read what you sent, drill short and long presses, learn by sound with flash cards, hear endless practice, type letters and CW phrases. Keying goes out over USB or Bluetooth MIDI in the Vail format.
License: GPL-3.0
URL: https://github.com/daviddwlee84/fm1-morse
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/morse-0.8.fwsc

%description
Learn and use Morse code: key on the piano keys (straight key or iambic paddles) and read what you sent, drill short and long presses, learn by sound with flash cards, hear endless practice, type letters and CW phrases. Keying goes out over USB or Bluetooth MIDI in the Vail format.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8-1
- update to Wed Dec 30 2026-1