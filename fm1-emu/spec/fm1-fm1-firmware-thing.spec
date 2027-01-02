# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-fm1-firmware-thing.webp

Name: fm1-fm1-firmware-thing
Version: 1.0
Release: 1%{?dist}
Summary: A texture and drone sampler that plays by itself. Eight voices turn hard disks, a coffee maker, a projector and church bells into slowly changing melodies, grains and drones. Write 16 steps and let them drift away and come back, hold layers, or resample what you play into a new sound.
License: GPL-3.0
URL: https://github.com/refotografia/fm1-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1firmwarething-1.0.fwsc

%description
A texture and drone sampler that plays by itself. Eight voices turn hard disks, a coffee maker, a projector and church bells into slowly changing melodies, grains and drones. Write 16 steps and let them drift away and come back, hold layers, or resample what you play into a new sound.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Sat Jan 02 2027-1