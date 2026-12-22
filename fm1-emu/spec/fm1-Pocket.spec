# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# fm1-Pocket.webp

Name: fm1-Pocket
Version: 0.40
Release: 1%{?dist}
Summary: A generative drummer that starts playing when you power on. Pick a style and one of six kits, let the arrangement evolve, then hold any of 27 keys to reshape the beat. Switch to drum pads and play a phrase for Pocket to answer.
License: MPL-2.0
URL: https://github.com/chalybion37/fm1-pocket
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pocket-0.40.fwsc

%description
A generative drummer that starts playing when you power on. Pick a style and one of six kits, let the arrangement evolve, then hold any of 27 keys to reshape the beat. Switch to drum pads and play a phrase for Pocket to answer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.40-1
- update to Tue Dec 22 2026-1