# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_Audio_Router.webp

Name: fm1-FM1_Audio_Router
Version: 0.7.2
Release: 1%{?dist}
Summary: USB audio interface and Bluetooth audio receiver with FX
License: MPL-2.0
URL: https://github.com/maxravedj/fm1-audio-router
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/audiorouter-0.7.2.fwsc

%description
USB audio interface and Bluetooth audio receiver with FX

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.2-1
- update to Wed Dec 30 2026-1