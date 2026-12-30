# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OrGigs.webp

Name: fm1-OrGigs
Version: 1.5
Release: 1%{?dist}
Summary: It's an organ. Nine drawbars for each of two manuals and four for the pedal, 84 free-running tone generators with no voice stealing, sixteen models from tonewheel and combo organs to four historical pipe organs and free reeds, percussion, rotary, drive, delay and reverb, 16 performance setups…
License: GPL-3.0
URL: https://github.com/orgelbobo/orgigs
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orgigs-1.5.fwsc

%description
It's an organ. Nine drawbars for each of two manuals and four for the pedal, 84 free-running tone generators with no voice stealing, sixteen models from tonewheel and combo organs to four historical pipe organs and free reeds, percussion, rotary, drive, delay and reverb, 16 performance setups…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5-1
- update to Wed Dec 30 2026-1