# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KLP_Darkvave.webp

Name: fm1-KLP_Darkvave
Version: 0.15
Release: 1%{?dist}
Summary: Seven keys fire seven EBM and darkwave beats, each with its own drum pattern and 16th-note bassline. The twenty keys above play a six-voice lead with tempo-synced delay and reverb. Beats, basslines and patches are all editable on the device, and the bass can follow the lowest key you hold.
License: MPL-2.0
URL: https://github.com/Kaikani/klp-darkvave
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/klpdarkvave-0.15.fwsc

%description
Seven keys fire seven EBM and darkwave beats, each with its own drum pattern and 16th-note bassline. The twenty keys above play a six-voice lead with tempo-synced delay and reverb. Beats, basslines and patches are all editable on the device, and the bass can follow the lowest key you hold.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.15-1
- update to Wed Dec 30 2026-1