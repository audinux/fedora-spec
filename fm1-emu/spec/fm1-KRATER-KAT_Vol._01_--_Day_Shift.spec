# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KRATER-KAT_Vol._01_--_Day_Shift.webp

Name: fm1-KRATER-KAT_Vol._01_--_Day_Shift
Version: 1.0.0
Release: 1%{?dist}
Summary: Day Shift brings eight soul melodies, eight hip-hop drum loops and eight scratches to the FM-1. Chop drums on the left and melodies on the right, play 16 slices in SEQ or cut in a scratch. Turn a dial and the cat swaps records on the next half bar.
License: MPL-2.0
URL: https://github.com/Julian071799/KRATER-KAT
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kraterkatvol01dayshift-1.0.0.fwsc

%description
Day Shift brings eight soul melodies, eight hip-hop drum loops and eight scratches to the FM-1. Chop drums on the left and melodies on the right, play 16 slices in SEQ or cut in a scratch. Turn a dial and the cat swaps records on the next half bar.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1