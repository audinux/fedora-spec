# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-WONDER.webp

Name: fm1-WONDER
Version: 1.1
Release: 1%{?dist}
Summary: Seven Christmas carols, each with its own stained-glass window. Turn one knob and a plain carol opens into a slow, shimmering soundscape while its window folds into a kaleidoscope. Press HOME and it glides back. Edit the MIDI files to add your own.
License: MPL-2.0
URL: https://github.com/TomWebster/fm1-wonder
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wonder-1.1.fwsc

%description
Seven Christmas carols, each with its own stained-glass window. Turn one knob and a plain carol opens into a slow, shimmering soundscape while its window folds into a kaleidoscope. Press HOME and it glides back. Edit the MIDI files to add your own.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1