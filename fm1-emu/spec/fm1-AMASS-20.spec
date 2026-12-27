# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-AMASS-20.webp

Name: fm1-AMASS-20
Version: 1.2.1
Release: 1%{?dist}
Summary: AMASS-20 is an independent digital replica of the Korg MS-20 for the FM-1. Explore 48 sounds and 10 guided patch recipes. Trace cables, probe virtual voltages and use the external signal processor to turn USB audio into pitch and triggers. Save your MIDI settings for the next session.
License: MPL-2.0
URL: https://github.com/krachmaninoff/amass-20
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/amass20-1.2.1.fwsc

%description
AMASS-20 is an independent digital replica of the Korg MS-20 for the FM-1. Explore 48 sounds and 10 guided patch recipes. Trace cables, probe virtual voltages and use the external signal processor to turn USB audio into pitch and triggers. Save your MIDI settings for the next session.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to Sun Dec 27 2026-1