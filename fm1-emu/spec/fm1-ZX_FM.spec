# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ZX_FM.webp

Name: fm1-ZX_FM
Version: 1.0
Release: 1%{?dist}
Summary: A ZX Spectrum: the 16K, 48K, 128K, +2, +2A, +3 and Pentagon, on its own ROM and BASIC written from scratch or your ROMs. The AY and TurboSound on the second core, tapes, snapshots, TR-DOS and +3 disks, every key and knob mappable, joysticks, mice, the ZX Printer, USB audio.
License: GPL-3.0
URL: https://github.com/hitosu/zxfm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/zxfm-1.0.fwsc

%description
A ZX Spectrum: the 16K, 48K, 128K, +2, +2A, +3 and Pentagon, on its own ROM and BASIC written from scratch or your ROMs. The AY and TurboSound on the second core, tapes, snapshots, TR-DOS and +3 disks, every key and knob mappable, joysticks, mice, the ZX Printer, USB audio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1